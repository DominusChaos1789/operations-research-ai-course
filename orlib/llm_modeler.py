"""LLMs as an OR modelling assistant.

Pipeline (the 'human-in-the-loop modeller' pattern):

    word problem --Claude--> structured LP/MILP (validated JSON)
                 --PuLP/CBC--> exact optimal solution
                 --Claude--> plain-language explanation for a manager

The LLM never "does the arithmetic": it translates text into a formal model, and a
certified solver computes the optimum. This split keeps answers verifiable.

Credentials: run `ant auth login` (or set ANTHROPIC_API_KEY) before calling Claude.
"""
from __future__ import annotations

import json
from typing import Literal

import pulp
from pydantic import BaseModel, Field

MODEL = "claude-opus-5-5"


# ---------------------------------------------------------------- schema the LLM must fill
class Term(BaseModel):
    variable: str = Field(description="Name of a declared decision variable")
    coefficient: float


class Variable(BaseModel):
    name: str = Field(description="Short identifier, letters/digits/underscore only")
    description: str
    lower: float = 0.0
    upper: float | None = None
    integer: bool = False


class Constraint(BaseModel):
    name: str
    description: str
    terms: list[Term]
    sense: Literal["<=", ">=", "="]
    rhs: float


class LPModel(BaseModel):
    sense: Literal["maximize", "minimize"]
    objective_description: str
    objective: list[Term]
    variables: list[Variable]
    constraints: list[Constraint]
    assumptions: list[str] = Field(description="Every assumption made while modelling")


SYSTEM = """You are an expert operations-research modeller (in the tradition of Taha,
Hillier & Lieberman and Winston). Translate the user's word problem into a linear or
mixed-integer linear program.

Rules:
- Every quantity in the objective and constraints must be linear in the decision variables.
- Declare every variable you use; use integer=true only when fractional values are meaningless.
- Do not solve the problem: only formulate it. A solver will compute the optimum.
- List any assumption you had to make (missing data, interpretation choices)."""


def _client():
    import anthropic  # imported lazily so the rest of the course works without the SDK
    return anthropic.Anthropic()


def formulate(problem: str, client=None) -> LPModel:
    """Ask Claude for a structured formulation (validated against the Pydantic schema)."""
    client = client or _client()
    response = client.beta.messages.parse(
        model=MODEL,
        max_tokens=16000,
        system=SYSTEM,
        messages=[{"role": "user", "content": problem}],
        output_format=LPModel,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",          # if a safety classifier declines, retry on a fallback model
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("The model declined to formulate this problem.")
    return response.parsed_output


def to_pulp(model: LPModel) -> tuple[pulp.LpProblem, dict]:
    sense = pulp.LpMaximize if model.sense == "maximize" else pulp.LpMinimize
    prob = pulp.LpProblem("llm_model", sense)
    xs = {v.name: pulp.LpVariable(v.name, lowBound=v.lower, upBound=v.upper,
                                  cat="Integer" if v.integer else "Continuous")
          for v in model.variables}

    def expr(terms):
        unknown = [t.variable for t in terms if t.variable not in xs]
        if unknown:
            raise ValueError(f"undeclared variables in model: {unknown}")
        return pulp.lpSum(t.coefficient * xs[t.variable] for t in terms)

    prob += expr(model.objective)
    for c in model.constraints:
        lhs = expr(c.terms)
        prob += (lhs <= c.rhs if c.sense == "<=" else lhs >= c.rhs if c.sense == ">=" else lhs == c.rhs), c.name
    return prob, xs


def solve(model: LPModel) -> dict:
    prob, xs = to_pulp(model)
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    out = {"status": pulp.LpStatus[prob.status],
           "objective": pulp.value(prob.objective),
           "values": {k: v.value() for k, v in xs.items()}}
    if all(not v.integer for v in model.variables):   # duals only meaningful for pure LPs
        out["shadow_prices"] = {name: c.pi for name, c in prob.constraints.items()}
    return out


def explain(problem: str, model: LPModel, solution: dict, client=None) -> str:
    """Turn the solver output into a short managerial report."""
    client = client or _client()
    prompt = (f"Problem:\n{problem}\n\nFormulation (JSON):\n{model.model_dump_json(indent=1)}\n\n"
              f"Solver output:\n{json.dumps(solution, indent=1)}\n\n"
              "Write a short report for a manager: the recommended decision, the optimal "
              "objective, which constraints are binding and what their shadow prices mean "
              "in money terms. Use only numbers that appear in the solver output.")
    response = client.beta.messages.create(
        model=MODEL, max_tokens=16000,
        messages=[{"role": "user", "content": prompt}],
        betas=["server-side-fallback-2026-07-01"], fallbacks="default",
    )
    if response.stop_reason == "refusal":
        return "(the model declined to write the explanation)"
    return "".join(b.text for b in response.content if b.type == "text")
