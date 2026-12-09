"""Module 14 - exercise helpers.

E14.1-E14.3 need Claude (`--live`). This script evaluates a formulation against a
known-correct reference: the core skill when you let an AI write models for you.

    python modules/14_llm_modeling_assistant/exercises.py                 # checks the cached model
    python modules/14_llm_modeling_assistant/exercises.py --live          # asks Claude for 3 problems
"""
import argparse
import math

import pulp

from orlib.llm_modeler import formulate, solve

# Benchmark: word problems from earlier modules with their verified optimal objective.
BENCHMARK = {
    "workshop (Module 01)": (
        "A workshop makes tables and chairs. A table earns $30 and needs 2 carpentry hours and "
        "1 finishing hour; a chair earns $20 and needs 1 carpentry hour and 1 finishing hour. "
        "There are 100 carpentry hours and 80 finishing hours. At most 40 tables can be sold. "
        "Maximise profit.", 1800.0),
    "fire stations (Module 06)": (
        "A city has 6 districts. Candidate station sites cover districts as follows: site 1 covers "
        "1,2; site 2 covers 1,2,3; site 3 covers 3,4; site 4 covers 4,5,6; site 5 covers 5,6; "
        "site 6 covers 2,6. Every district must be covered by at least one station. "
        "Minimise the number of stations.", 2.0),
    "nurse shifts (Module 01)": (
        "A hospital needs at least 4, 8, 10, 7, 12 and 4 nurses in six consecutive 4-hour blocks "
        "starting at midnight (the day repeats). Each nurse works 8 consecutive hours (two blocks). "
        "Minimise the number of nurses.", 26.0),
}

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true")
args = parser.parse_args()

if not args.live:
    print("Offline mode: run with --live to let Claude formulate the benchmark problems.")
    print("Reference answers:", {k: v for k, (_, v) in BENCHMARK.items()})
else:
    correct = 0
    for name, (text, reference) in BENCHMARK.items():
        model = formulate(text)
        sol = solve(model)
        ok = sol["status"] == "Optimal" and math.isclose(sol["objective"], reference, rel_tol=1e-6)
        correct += ok
        print(f"{name:<28} LLM model -> {sol['status']}, z = {sol['objective']}  "
              f"reference = {reference}  {'OK' if ok else 'MISMATCH - inspect the formulation!'}")
    print(f"\nScore: {correct}/{len(BENCHMARK)}")
print("PuLP version:", pulp.__version__)
