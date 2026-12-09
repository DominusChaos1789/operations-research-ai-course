"""Network models (Taha Ch. 6; Hillier & Lieberman "Network Optimization Models";
Winston "Network Models").

Graphs are plain dicts so the algorithms stay visible:
    graph = {"A": {"B": 4, "C": 2}, "B": {"D": 5}, ...}
"""
from __future__ import annotations

import heapq
import math
from collections import deque


def dijkstra(graph: dict, source):
    """Shortest paths from source (non-negative arc lengths). Returns (dist, pred)."""
    dist = {source: 0.0}
    pred = {source: None}
    heap = [(0.0, source)]
    done = set()
    while heap:
        d, u = heapq.heappop(heap)
        if u in done:
            continue
        done.add(u)
        for v, w in graph.get(u, {}).items():
            if w < 0:
                raise ValueError("Dijkstra needs non-negative arc lengths")
            nd = d + w
            if nd < dist.get(v, math.inf):
                dist[v], pred[v] = nd, u
                heapq.heappush(heap, (nd, v))
    return dist, pred


def path_to(pred: dict, target) -> list:
    path = []
    while target is not None:
        path.append(target); target = pred[target]
    return path[::-1]


def floyd_warshall(nodes: list, graph: dict):
    """All-pairs shortest paths (allows negative arcs, no negative cycles)."""
    d = {i: {j: (0 if i == j else graph.get(i, {}).get(j, math.inf)) for j in nodes} for i in nodes}
    for k in nodes:
        for i in nodes:
            for j in nodes:
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    return d


def kruskal(nodes: list, edges: list[tuple]):
    """Minimum spanning tree. edges = [(u, v, w), ...]. Returns (tree_edges, total_weight)."""
    parent = {v: v for v in nodes}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]; v = parent[v]
        return v

    tree, total = [], 0.0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv; tree.append((u, v, w)); total += w
    return tree, total


def max_flow(capacity: dict, source, sink):
    """Edmonds-Karp (BFS augmenting paths). Returns (flow_value, flow_dict, min_cut_source_side)."""
    residual: dict = {}
    for u, arcs in capacity.items():
        for v, c in arcs.items():
            residual.setdefault(u, {}); residual.setdefault(v, {})
            residual[u][v] = residual[u].get(v, 0) + c
            residual[v].setdefault(u, 0)
    value = 0
    while True:
        pred = {source: None}
        q = deque([source])
        while q and sink not in pred:
            u = q.popleft()
            for v, c in residual[u].items():
                if c > 0 and v not in pred:
                    pred[v] = u; q.append(v)
        if sink not in pred:
            break
        bottleneck, v = math.inf, sink
        while pred[v] is not None:
            bottleneck = min(bottleneck, residual[pred[v]][v]); v = pred[v]
        v = sink
        while pred[v] is not None:
            u = pred[v]
            residual[u][v] -= bottleneck; residual[v][u] += bottleneck; v = u
        value += bottleneck
    flow = {u: {v: c - residual[u][v] for v, c in arcs.items()} for u, arcs in capacity.items()}
    cut = set(pred)  # nodes reachable from the source in the final residual graph
    return value, flow, cut


# ---------------------------------------------------------------- project scheduling
def cpm(activities: dict):
    """Critical Path Method.

    activities = {"A": (duration, ["predecessors"...]), ...}
    Returns dict with ES, EF, LS, LF, slack per activity, project length and critical path.
    """
    order, seen = [], set()

    def visit(a):
        if a in seen:
            return
        for p in activities[a][1]:
            visit(p)
        seen.add(a); order.append(a)

    for a in activities:
        visit(a)
    ES, EF = {}, {}
    for a in order:
        dur, preds = activities[a]
        ES[a] = max((EF[p] for p in preds), default=0.0)
        EF[a] = ES[a] + dur
    length = max(EF.values())
    succ = {a: [b for b in activities if a in activities[b][1]] for a in activities}
    LS, LF = {}, {}
    for a in reversed(order):
        LF[a] = min((LS[s] for s in succ[a]), default=length)
        LS[a] = LF[a] - activities[a][0]
    slack = {a: LS[a] - ES[a] for a in activities}
    critical = [a for a in order if abs(slack[a]) < 1e-9]
    return {"ES": ES, "EF": EF, "LS": LS, "LF": LF, "slack": slack,
            "length": length, "critical": critical}


def pert(activities: dict):
    """PERT with three time estimates: activities = {"A": ((a, m, b), [preds])}.

    Returns (cpm_result, mean_length, variance_of_critical_path). If several critical paths
    tie, the one with the largest variance is used (the most conservative choice).
    """
    means = {k: ((a + 4 * m + b) / 6, preds) for k, ((a, m, b), preds) in activities.items()}
    var = {k: ((b - a) / 6) ** 2 for k, ((a, m, b), _) in activities.items()}
    res = cpm(means)
    crit = set(res["critical"])
    path_var = {}
    for a in res["critical"]:                       # topological order
        prev = [path_var[p] for p in means[a][1]
                if p in crit and abs(res["EF"][p] - res["ES"][a]) < 1e-9]
        path_var[a] = var[a] + max(prev, default=0.0)
    total = max(v for a, v in path_var.items() if abs(res["EF"][a] - res["length"]) < 1e-9)
    return res, res["length"], total


def normal_cdf(z: float) -> float:
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))
