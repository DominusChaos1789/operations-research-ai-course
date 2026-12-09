# Module 14 — Large Language Models as OR Modelling Assistants

## Learning objectives
* Use an LLM (Claude, via the Anthropic API) to turn a word problem into a structured LP/MILP.
* Keep the roles separate: the **LLM formulates**, a **solver computes**, a **human verifies**.
* Validate LLM output with a schema (Pydantic + structured outputs) and with benchmark problems.
* Write solver results up for managers without letting the LLM invent numbers.

## Readings
* Taha Ch. 2 and Williams' *Model Building in Mathematical Programming* — the modelling skill
  the LLM is imitating; you need it to judge the output.
* Anthropic documentation: *Structured outputs* and *Messages API*
  (https://platform.claude.com/docs).
* Research context: recent work on LLMs for optimisation modelling (e.g. the NL4Opt competition,
  OptiMUS and ORLM papers) — search for them and compare their benchmarks with ours.

## The pipeline (`orlib/llm_modeler.py`)

```
word problem ──Claude (structured output)──► LPModel (JSON, validated by Pydantic)
             ──PuLP / CBC──────────────────► exact optimum + shadow prices
             ──Claude────────────────────────► managerial explanation (only solver numbers)
```

* `formulate(problem)` calls `client.beta.messages.parse(..., output_format=LPModel)`, so the
  response must match the schema (variables, constraints, senses, assumptions).
  It uses model `claude-opus-5-5` with server-side refusal fallbacks enabled.
* `solve(model)` builds a PuLP model and returns status, objective, variable values and (for pure
  LPs) shadow prices. Undeclared variables raise an error instead of being silently ignored.
* `explain(...)` asks Claude for a short report restricted to the solver's numbers.

## Setup
```bash
pip install anthropic
ant auth login          # or: set ANTHROPIC_API_KEY
python modules/14_llm_modeling_assistant/lab.py             # offline, cached formulation
python modules/14_llm_modeling_assistant/lab.py --live      # Claude formulates + explains
python modules/14_llm_modeling_assistant/lab.py --live --problem my_problem.txt
```
Live calls are billed to your Anthropic account (a few cents per problem).

## Lab (`lab.py`)
A brewery product-mix problem. Offline, the cached formulation (`sample_formulation.json`) is
solved: lager = 20, IPA = 25, profit = $5,050. With `--live`, Claude formulates the model from
the text, the solver solves it, and Claude explains the result.

## Exercises
**E14.1 Benchmark.** Run `exercises.py --live`: Claude formulates three problems from earlier
modules whose optima you already know (1800, 2, 26). Inspect every mismatch: was it the
formulation, an assumption, or the problem text?

**E14.2 Ambiguity.** Rewrite the brewery problem so that it is ambiguous (e.g. "about 10 IPA
barrels"). What assumptions does Claude record? How would you change the prompt so it asks a
question instead of assuming?

**E14.3 Integer detection.** Change "barrels" to "trucks" in a problem. Does the model switch to
integer variables? Should it?

**E14.4 Critic loop.** Extend the pipeline with a second call that receives the problem and the
JSON and must list errors only (no rewrite). Measure on E14.1 whether it catches mistakes.

**E14.5 Book problems.** Take five formulation problems from Taha Ch. 2 or Winston's LP chapter,
type them in your own words, and score Claude's formulations against your own solutions.

## Good practice and pitfalls
* **Never trust a number the LLM computed itself** — use the solver.
* An LLM formulation that solves to "Optimal" can still be **wrong** (a missing constraint makes
  the optimum *better*). Benchmark on problems with known answers.
* Keep a record of the model's **assumptions**: they are where most disagreements live.
* Do not send confidential company data to an external API without permission.

<details><summary>Answers</summary>

* Lab: lager = 20, IPA = 25, z = $5,050. Bottling and storage are binding (shadow prices $40 per
  bottling hour and $50 per barrel of storage); brewing has 10 spare hours.
* E14.1-E14.5 depend on the model's output: the point is the verification process.
</details>
