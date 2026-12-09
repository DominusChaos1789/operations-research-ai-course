"""Module 01 - solutions to the exercises in README.md.
Try to formulate each model on paper first, then compare with the code below.
"""
import numpy as np
import pulp
from scipy.optimize import linprog

from orlib.plotting import plot_lp_2d


def solve(prob):
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    return pulp.LpStatus[prob.status], pulp.value(prob.objective)


# E1.1 Diet problem (graphical) --------------------------------------------------------
# Feeds: corn (x1, $0.30/kg), soy meal (x2, $0.90/kg). Daily mix must supply
#   protein  0.09 x1 + 0.60 x2 >= 0.30 * (x1 + x2)   (at least 30% protein)
#   fiber    0.02 x1 + 0.06 x2 <= 0.05 * (x1 + x2)   (at most 5% fiber)
#   total    x1 + x2 >= 800 kg
print("E1.1 diet")
c = np.array([0.30, 0.90])
A_ub = [[-(0.09 - 0.30), -(0.60 - 0.30)],   # protein  (>= turned into <=)
        [0.02 - 0.05, 0.06 - 0.05],         # fiber
        [-1, -1]]                           # total
b_ub = [0, 0, -800]
r = linprog(c, A_ub=A_ub, b_ub=b_ub, method="highs")
print(f"  corn = {r.x[0]:.2f} kg, soy = {r.x[1]:.2f} kg, cost = ${r.fun:.2f}")

# E1.2 Product mix with three products ----------------------------------------------
print("E1.2 product mix")
p = pulp.LpProblem("mix", pulp.LpMaximize)
x = {k: pulp.LpVariable(k, lowBound=0) for k in ["basic", "pro", "deluxe"]}
p += 40 * x["basic"] + 55 * x["pro"] + 70 * x["deluxe"]
p += 1 * x["basic"] + 2 * x["pro"] + 3 * x["deluxe"] <= 240, "assembly"
p += 2 * x["basic"] + 1 * x["pro"] + 2 * x["deluxe"] <= 220, "testing"
p += x["deluxe"] >= 20, "deluxe_contract"
p += x["basic"] <= 2 * (x["pro"] + x["deluxe"]), "basic_share"
status, z = solve(p)
print(f"  {status}: profit = {z:.2f}", {k: round(v.value(), 2) for k, v in x.items()})

# E1.3 Shift scheduling (integer) -------------------------------------------------
print("E1.3 shift scheduling")
need = [4, 8, 10, 7, 12, 4]          # nurses needed in six 4-hour blocks, starting 00:00
p = pulp.LpProblem("shifts", pulp.LpMinimize)
y = [pulp.LpVariable(f"start_{k}", lowBound=0, cat="Integer") for k in range(6)]
p += pulp.lpSum(y)
for k in range(6):                    # an 8-hour shift covers its block and the next one
    p += y[k] + y[k - 1] >= need[k]
status, z = solve(p)
print(f"  {status}: nurses = {z:.0f}, starts per block = {[int(v.value()) for v in y]}")

# E1.4 Multi-period investment -----------------------------------------------------
print("E1.4 investment")
p = pulp.LpProblem("invest", pulp.LpMaximize)
A_ = [pulp.LpVariable(f"A{t}", lowBound=0) for t in range(1, 4)]   # 1-year bond, 6%
B_ = pulp.LpVariable("B1", lowBound=0)                              # 3-year note, 21% total
cash = [pulp.LpVariable(f"cash{t}", lowBound=0) for t in range(1, 5)]
p += cash[3]                                                       # money at start of year 4
p += A_[0] + B_ + cash[0] == 100_000
p += A_[1] + cash[1] == 1.06 * A_[0] + cash[0]
p += A_[2] + cash[2] == 1.06 * A_[1] + cash[1]
p += cash[3] == 1.06 * A_[2] + 1.21 * B_ + cash[2]
p += B_ <= 50_000, "note_limit"
status, z = solve(p)
print(f"  {status}: final wealth = ${z:,.2f}; B1 = {B_.value():,.0f}, A1 = {A_[0].value():,.0f}")

print("Figure:", plot_lp_2d([[0.21, -0.30], [-0.03, 0.01], [-1, -1]], [0, 0, -800], c,
                            optimum=r.x, xmax=1000, ymax=1000,
                            labels=["protein", "fiber", "total"], filename="m01_diet.png"))
