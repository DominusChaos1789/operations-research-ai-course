# Capstone Project — An End-to-End OR Study

Pick a real (or realistic) organisation — a café, a clinic, a warehouse, a bus line, your
university — and deliver a decision study that uses **at least three** course modules, including
**at least one** AI module (12, 13 or 14).

## Deliverables
1. **Problem statement** (1 page): decisions, objectives, constraints, data sources.
2. **Models**: mathematical formulation of each model, written by you (an LLM may critique it).
3. **Code**: a folder `projects/<your_name>/` with scripts that reproduce every number in your
   report, using `orlib`, PuLP or SciPy. Include a `README.md` with run instructions.
4. **Validation**: a check of each model against a simpler case you can solve by hand, and a
   sensitivity analysis (shadow prices, scenarios or simulation).
5. **Report** (≤ 6 pages) for a manager: recommendation, expected impact, risks, assumptions.

## Example project ideas
| Idea | Modules |
|------|---------|
| Coffee-shop chain: demand forecast → daily orders → delivery routes | 13, 08, 12 |
| Clinic: patient arrivals → number of doctors → shift scheduling | 09, 01/06 |
| Warehouse: supplier choice → transportation plan → stock policy with RL | 04, 06, 13 |
| Construction project: CPM/PERT with risk → crashing decisions as an LP | 05, 03 |
| Bank branch: queueing + simulation of a new appointment policy | 09, 11 |
| "Ask the model": a chat tool where managers describe a problem and get a verified LP | 14, 01, 03 |

## Grading rubric (100 pts)
| Criterion | Pts |
|-----------|-----|
| Correct and clearly explained formulations | 25 |
| Reproducible code and validation | 25 |
| Appropriate use of AI techniques, with evidence that their output was checked | 20 |
| Sensitivity / risk analysis | 15 |
| Managerial report quality | 15 |

## Rules for using AI assistants
* Allowed and encouraged: brainstorming, critiquing your formulation, writing boilerplate code,
  explaining concepts.
* Required: state in the report where and how an AI assistant was used.
* Not allowed: presenting a number computed by an LLM without reproducing it with a solver or a
  script.
