"""Module 14 lab - an LLM (Claude) as an operations-research modelling assistant.

    python modules/14_llm_modeling_assistant/lab.py            # offline: uses a saved formulation
    python modules/14_llm_modeling_assistant/lab.py --live     # calls Claude (needs credentials)

Credentials for --live:  `ant auth login`  (or set ANTHROPIC_API_KEY).
"""
import argparse
import json
from pathlib import Path

from orlib.llm_modeler import LPModel, explain, formulate, solve

HERE = Path(__file__).parent
PROBLEM = """A small brewery makes two beers: a lager and an IPA.
Each barrel of lager needs 2 hours of brewing and 1 hour of bottling and earns $90 profit.
Each barrel of IPA needs 3 hours of brewing and 2 hours of bottling and earns $130 profit.
This week there are 120 brewing hours and 70 bottling hours available.
A distributor has already ordered at least 10 barrels of IPA, and the warehouse can store
at most 45 barrels in total. How many barrels of each beer should be produced?"""

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true", help="call Claude instead of the cached model")
parser.add_argument("--problem", type=Path, help="text file with your own word problem")
args = parser.parse_args()
problem = args.problem.read_text(encoding="utf-8") if args.problem else PROBLEM

print("WORD PROBLEM\n" + problem + "\n")
if args.live:
    model = formulate(problem)
    (HERE / "last_formulation.json").write_text(model.model_dump_json(indent=2), encoding="utf-8")
else:
    model = LPModel.model_validate_json((HERE / "sample_formulation.json").read_text(encoding="utf-8"))

print("FORMULATION (" + ("from Claude" if args.live else "cached example") + ")")
print(f"  {model.sense} " + " + ".join(f"{t.coefficient:g} {t.variable}" for t in model.objective))
for c in model.constraints:
    lhs = " + ".join(f"{t.coefficient:g} {t.variable}" for t in c.terms)
    print(f"  {c.name:<16} {lhs} {c.sense} {c.rhs:g}")
print("  assumptions:", *model.assumptions, sep="\n   - ")

solution = solve(model)
print("\nSOLVER (PuLP/CBC)\n" + json.dumps(solution, indent=2))

if args.live:
    print("\nEXPLANATION (Claude)\n" + explain(problem, model, solution))
