"""Cross-check every teaching algorithm against a production solver."""
import math

import networkx as nx
import numpy as np
import pulp
import pytest
from scipy.optimize import linear_sum_assignment, linprog

from orlib import decision, dynamic, integer, inventory, markov, metaheuristics, networks, queueing
from orlib.learning import InventoryMDP, evaluate_policy, q_learning
from orlib.sensitivity import cost_ranging, rhs_ranging
from orlib.simplex import simplex_max, two_phase
from orlib.transportation import hungarian, modi, northwest_corner


# ---------------------------------------------------------------- linear programming
@pytest.mark.parametrize("seed", range(10))
def test_simplex_matches_highs(seed):
    rng = np.random.default_rng(seed)
    m, n = 4, 5
    A = rng.integers(1, 10, (m, n)); b = rng.integers(10, 50, m); c = rng.integers(1, 20, n)
    ours = simplex_max(c, A, b)
    ref = linprog(-c, A_ub=A, b_ub=b, method="highs")
    assert ours.status == "optimal"
    assert ours.objective == pytest.approx(-ref.fun)
    assert ours.duals == pytest.approx(-ref.ineqlin.marginals, abs=1e-7)


def test_two_phase_mixed_constraints():
    r = two_phase([5, 4, 3], [[1, 1, 1], [2, 1, 0], [0, 1, 2]], [10, 6, 8], ["=", ">=", ">="],
                  maximize=False)
    assert r.objective == pytest.approx(36)
    assert two_phase([1, 1], [[1, 1], [1, 1]], [2, 5], ["<=", ">="]).status == "infeasible"


def test_bland_avoids_cycling():
    c = [0.75, -20, 0.5, -6]
    A = [[0.25, -8, -1, 9], [0.5, -12, -0.5, 3], [0, 0, 1, 0]]
    assert simplex_max(c, A, [0, 0, 1], rule="bland").objective == pytest.approx(1.25)


def test_sensitivity_ranges_workshop():
    r = simplex_max([30, 20], [[2, 1], [1, 1], [1, 0]], [100, 80, 40])
    ranges = rhs_ranging(r, [100, 80, 40])
    assert (ranges[0].lower, ranges[0].upper) == pytest.approx((80, 120))
    costs = cost_ranging(r, [30, 20])
    assert (costs[1].lower, costs[1].upper) == pytest.approx((15, 30))


# ---------------------------------------------------------------- transportation / assignment
@pytest.mark.parametrize("seed", range(8))
def test_modi_matches_lp(seed):
    rng = np.random.default_rng(seed)
    m, n = 3, 4
    cost = rng.integers(1, 20, (m, n))
    supply = rng.integers(10, 40, m); demand = rng.integers(10, 40, n)
    X0, b0 = northwest_corner(*map(list, (supply, demand))) if supply.sum() == demand.sum() else (None, None)
    _, z, _ = modi(cost, supply, demand, X=X0, basis=b0)
    p = pulp.LpProblem("t", pulp.LpMinimize)
    x = {(i, j): pulp.LpVariable(f"x{i}{j}", lowBound=0) for i in range(m) for j in range(n)}
    p += pulp.lpSum(cost[i, j] * x[i, j] for i, j in x)
    tot = min(supply.sum(), demand.sum())
    for i in range(m):
        p += pulp.lpSum(x[i, j] for j in range(n)) <= supply[i]
    for j in range(n):
        p += pulp.lpSum(x[i, j] for i in range(m)) <= demand[j]
    p += pulp.lpSum(x.values()) == tot
    p.solve(pulp.PULP_CBC_CMD(msg=False))
    assert z == pytest.approx(pulp.value(p.objective))


@pytest.mark.parametrize("shape", [(5, 5), (4, 6), (6, 4)])
def test_hungarian_matches_scipy(shape):
    C = np.random.default_rng(1).integers(1, 50, shape)
    _, total = hungarian(C)
    r, c = linear_sum_assignment(C)
    assert total == pytest.approx(C[r, c].sum())


# ---------------------------------------------------------------- networks
def test_networks_match_networkx():
    rng = np.random.default_rng(3)
    G = nx.gnp_random_graph(15, 0.3, seed=3, directed=True)
    graph = {u: {} for u in G}
    for u, v in G.edges:
        w = int(rng.integers(1, 20)); G[u][v]["weight"] = w; graph[u][v] = w
    dist, _ = networks.dijkstra(graph, 0)
    ref = nx.single_source_dijkstra_path_length(G, 0)
    assert dist == pytest.approx({k: float(v) for k, v in ref.items()})
    cap = {u: {v: G[u][v]["weight"] for v in G[u]} for u in G}
    for u, v in G.edges:
        G[u][v]["capacity"] = G[u][v]["weight"]
    if nx.has_path(G, 0, 14):
        assert networks.max_flow(cap, 0, 14)[0] == nx.maximum_flow_value(G, 0, 14)
    U = G.to_undirected()
    _, total = networks.kruskal(list(U), [(u, v, d["weight"]) for u, v, d in U.edges(data=True)])
    assert total == pytest.approx(nx.minimum_spanning_tree(U).size(weight="weight"))


def test_cpm():
    r = networks.cpm({"A": (5, []), "B": (3, []), "C": (8, ["A"]), "D": (4, ["A", "B"]),
                      "E": (6, ["B"]), "F": (3, ["C", "D"]), "G": (5, ["E", "D"])})
    assert r["length"] == 16 and r["critical"] == ["A", "C", "F"]


# ---------------------------------------------------------------- integer and dynamic programming
def test_branch_and_bound_matches_cbc():
    r = integer.branch_and_bound([5, 4], [[1, 1], [10, 6]], [5, 45])
    assert r.objective == pytest.approx(23)


def test_knapsack_matches_bruteforce():
    v, w = [12, 10, 8, 11, 14, 7, 9], [4, 6, 5, 7, 3, 1, 6]
    best = max(sum(v[i] for i in range(7) if m >> i & 1) for m in range(128)
               if sum(w[i] for i in range(7) if m >> i & 1) <= 15)
    assert dynamic.knapsack_01(v, w, 15)[0] == best


def test_value_iteration_and_q_learning():
    env = InventoryMDP()
    P, R = env.model()
    V, pol = dynamic.value_iteration(P, R, gamma=0.95)
    assert evaluate_policy(env, pol) == pytest.approx(V, rel=1e-6)
    _, pol_rl = q_learning(env, episodes=3000, seed=0)
    assert evaluate_policy(env, pol_rl)[0] >= 0.9 * V[0]


# ---------------------------------------------------------------- stochastic models
def test_queueing_formulas():
    assert queueing.mm1(8, 10)["L"] == pytest.approx(4)
    with pytest.raises(ValueError):
        queueing.mmc(10, 10, 1)                                  # rho = 1 is unstable
    assert queueing.mmc(8, 10, 1)["Lq"] == pytest.approx(queueing.mm1(8, 10)["Lq"])
    sim = queueing.simulate_mmc(18, 10, 3, n_customers=80_000, seed=2)
    assert sim["Wq"] == pytest.approx(queueing.mmc(18, 10, 3)["Wq"], rel=0.1)


def test_inventory():
    assert inventory.eoq(2400, 50, 3)["Q"] == pytest.approx(math.sqrt(2 * 50 * 2400 / 3))
    Q, price, _ = inventory.eoq_quantity_discount(2400, 50, 0.25, [(0, 12.0), (300, 11.5), (1000, 11.0)])
    assert (Q, price) == (1000, 11.0)


def test_markov():
    P = [[0.6, 0.3, 0.1], [0.3, 0.4, 0.3], [0.2, 0.4, 0.4]]
    pi = markov.steady_state(P)
    assert pi @ np.array(P) == pytest.approx(pi)
    assert markov.mean_first_passage(P)[0, 0] == pytest.approx(1 / pi[0])


def test_zero_sum_game():
    v, x, y = decision.solve_zero_sum([[3, -1], [-2, 4]])
    assert v == pytest.approx(1.0) and x == pytest.approx([0.6, 0.4])


def test_metaheuristics_reach_optimum_on_small_tsp():
    D = metaheuristics.distance_matrix(np.random.default_rng(5).uniform(0, 100, (8, 2)))
    _, opt = metaheuristics.brute_force(D)
    _, sa = metaheuristics.simulated_annealing(D, iters=5000)
    assert sa == pytest.approx(opt, rel=0.02)
