"""Canonical graph, flow, matching, and MST algorithms."""

from __future__ import annotations

import math
from collections import deque
from typing import Hashable, Iterable, Mapping, Sequence

from ._validation import reject_nan, require_integer

Number = int | float
Matrix = Sequence[Sequence[Number]]


def _validate_square_matrix(graph: Matrix, name: str = "graph") -> int:
    n = len(graph)
    if n == 0:
        raise ValueError(f"{name} must be non-empty")
    if any(len(row) != n for row in graph):
        raise ValueError(f"{name} must be square")
    for row in graph:
        for value in row:
            if isinstance(value, float) and math.isnan(value):
                raise ValueError(f"{name} cannot contain NaN")
    return n


def dijkstra_naive(graph: Matrix, source: int) -> list[float]:
    """Return shortest distances from *source* in a non-negative adjacency matrix.

    Zero means no edge except on the diagonal. This is the educational dense
    implementation. Time: O(V^2). Space: O(V).
    """
    n = _validate_square_matrix(graph)
    source = require_integer(source, "source")
    if not 0 <= source < n:
        raise ValueError("source out of range")
    for u in range(n):
        for v in range(n):
            if graph[u][v] < 0:
                raise ValueError("dijkstra requires non-negative weights")

    dist = [math.inf] * n
    visited = [False] * n
    dist[source] = 0.0
    for _ in range(n):
        current = -1
        for node in range(n):
            if not visited[node] and (current == -1 or dist[node] < dist[current]):
                current = node
        if current == -1 or math.isinf(dist[current]):
            break
        visited[current] = True
        for neighbor in range(n):
            weight = graph[current][neighbor]
            if neighbor == current or weight == 0 or math.isinf(weight):
                continue
            candidate = dist[current] + weight
            if candidate < dist[neighbor]:
                dist[neighbor] = candidate
    return dist


def prim_mst(graph: Matrix) -> list[tuple[int, int, Number]]:
    """Return dense Prim MST edges as ``(u, v, weight)``.

    Zero means no edge. The graph must be connected, undirected, and
    non-negative. Time: O(V^2). Space: O(V).
    """
    n = _validate_square_matrix(graph)
    for u in range(n):
        for v in range(n):
            if graph[u][v] < 0:
                raise ValueError("prim requires non-negative weights")
            if graph[u][v] != graph[v][u]:
                raise ValueError("prim requires a symmetric adjacency matrix")

    in_tree = [False] * n
    min_weight = [math.inf] * n
    parent = [-1] * n
    min_weight[0] = 0

    for _ in range(n):
        node = -1
        for candidate in range(n):
            if not in_tree[candidate] and (
                node == -1 or min_weight[candidate] < min_weight[node]
            ):
                node = candidate
        if node == -1 or math.isinf(min_weight[node]):
            raise ValueError("graph must be connected")
        in_tree[node] = True
        for neighbor in range(n):
            weight = graph[node][neighbor]
            if neighbor == node or weight == 0 or in_tree[neighbor]:
                continue
            if weight < min_weight[neighbor]:
                min_weight[neighbor] = weight
                parent[neighbor] = node

    return [(parent[v], v, graph[parent[v]][v]) for v in range(1, n)]


def kruskal_mst(
    num_vertices: int, edges: Iterable[tuple[int, int, Number]]
) -> list[tuple[int, int, Number]]:
    """Return a minimum spanning forest using Kruskal's algorithm.

    For a connected input this is the MST. Disconnected input intentionally
    returns a forest rather than pretending a spanning tree exists.
    Time: O(E log E). Space: O(V).
    """
    num_vertices = require_integer(num_vertices, "num_vertices")
    if num_vertices < 0:
        raise ValueError("num_vertices must be non-negative")
    edge_list = list(edges)
    for u, v, weight in edge_list:
        u = require_integer(u, "edge endpoint")
        v = require_integer(v, "edge endpoint")
        if not (0 <= u < num_vertices) or not (0 <= v < num_vertices):
            raise ValueError("edge endpoint out of range")
        if u == v:
            raise ValueError("self-loops are not useful in an MST")
        reject_nan(weight, "edge weight")
    edge_list.sort(key=lambda edge: (edge[2], edge[0], edge[1]))

    parent = list(range(num_vertices))
    rank = [0] * num_vertices

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> bool:
        root_a = find(a)
        root_b = find(b)
        if root_a == root_b:
            return False
        if rank[root_a] < rank[root_b]:
            root_a, root_b = root_b, root_a
        parent[root_b] = root_a
        if rank[root_a] == rank[root_b]:
            rank[root_a] += 1
        return True

    result: list[tuple[int, int, Number]] = []
    for u, v, weight in edge_list:
        if union(u, v):
            result.append((u, v, weight))
    return result


def _edmonds_karp_impl(
    capacity: Mapping[Hashable, Mapping[Hashable, Number]],
    source: Hashable,
    sink: Hashable,
) -> tuple[Number, dict[Hashable, dict[Hashable, Number]], dict[Hashable, dict[Hashable, Number]]]:
    """Run Edmonds-Karp and return ``(value, residual, original_capacity)``.

    The residual/detail form is kept private so the simple public API remains
    a maximum-flow value while tests can still validate conservation and cuts.
    """
    if source == sink:
        raise ValueError("source and sink must differ")

    residual: dict[Hashable, dict[Hashable, Number]] = {}
    original: dict[Hashable, dict[Hashable, Number]] = {}
    for u, row in capacity.items():
        residual.setdefault(u, {})
        original.setdefault(u, {})
        for v, cap in row.items():
            if cap < 0:
                raise ValueError("capacities must be non-negative")
            reject_nan(cap, "capacity")
            if isinstance(cap, float) and math.isinf(cap):
                raise ValueError("capacities must be finite")
            residual.setdefault(v, {})
            original.setdefault(v, {})
            residual[u][v] = residual[u].get(v, 0) + cap
            original[u][v] = original[u].get(v, 0) + cap
            residual[v].setdefault(u, 0)
    if source not in residual or sink not in residual:
        raise ValueError("source and sink must appear in the capacity map")

    max_flow: Number = 0
    while True:
        parent: dict[Hashable, Hashable | None] = {source: None}
        queue: deque[Hashable] = deque([source])
        while queue and sink not in parent:
            node = queue.popleft()
            for neighbor, cap in residual[node].items():
                if cap > 0 and neighbor not in parent:
                    parent[neighbor] = node
                    queue.append(neighbor)
                    if neighbor == sink:
                        break
        if sink not in parent:
            return max_flow, residual, original

        path_flow: Number = math.inf
        node = sink
        while node != source:
            prev = parent[node]
            assert prev is not None
            path_flow = min(path_flow, residual[prev][node])
            node = prev

        node = sink
        while node != source:
            prev = parent[node]
            assert prev is not None
            residual[prev][node] -= path_flow
            residual[node][prev] = residual[node].get(prev, 0) + path_flow
            node = prev
        max_flow += path_flow


def edmonds_karp(
    capacity: Mapping[Hashable, Mapping[Hashable, Number]],
    source: Hashable,
    sink: Hashable,
) -> Number:
    """Return maximum flow using Edmonds-Karp breadth-first augmentation.

    ``capacity[u][v]`` is the non-negative capacity of directed edge u→v.
    Time: O(V E^2). Space: O(V + E).
    """
    return _edmonds_karp_impl(capacity, source, sink)[0]


def bipartite_matching(
    graph: Mapping[Hashable, Iterable[Hashable]],
) -> dict[Hashable, Hashable]:
    """Return a maximum matching as ``left_vertex -> right_vertex``.

    Uses Kuhn's augmenting-path algorithm. Time: O(V E). Space: O(V + E).
    """
    adjacency = {u: list(vs) for u, vs in graph.items()}
    left_vertices = set(adjacency)
    right_vertices = {right for neighbors in adjacency.values() for right in neighbors}
    if left_vertices & right_vertices:
        raise ValueError("left and right vertex identities must be disjoint")
    match_right: dict[Hashable, Hashable] = {}

    def augment(left: Hashable, seen: set[Hashable]) -> bool:
        for right in adjacency.get(left, []):
            if right in seen:
                continue
            seen.add(right)
            if right not in match_right or augment(match_right[right], seen):
                match_right[right] = left
                return True
        return False

    for left in adjacency:
        augment(left, set())
    return {left: right for right, left in match_right.items()}


def stable_matching(
    men_preferences: Mapping[Hashable, Sequence[Hashable]],
    women_preferences: Mapping[Hashable, Sequence[Hashable]],
) -> dict[Hashable, Hashable]:
    """Return man-optimal Gale-Shapley matching as ``man -> woman``.

    Preference lists must be complete permutations of the opposite side.
    Time: O(n^2). Space: O(n^2) for woman-side rankings.
    """
    men = list(men_preferences)
    women = list(women_preferences)
    if len(men) != len(women) or not men:
        raise ValueError("men and women sides must be equally sized and non-empty")
    if set(men) & set(women):
        raise ValueError("men and women identities must be disjoint")

    def validate_exact_preferences(
        owners: list[Hashable],
        opposite: list[Hashable],
        preferences: Mapping[Hashable, Sequence[Hashable]],
        owner_label: str,
        opposite_label: str,
    ) -> None:
        expected = set(opposite)
        for person in owners:
            ranked = list(preferences[person])
            if (
                len(ranked) != len(opposite)
                or set(ranked) != expected
                or len(set(ranked)) != len(ranked)
            ):
                raise ValueError(
                    f"each {owner_label} must rank every {opposite_label} exactly once"
                )

    validate_exact_preferences(men, women, men_preferences, "man", "woman")
    validate_exact_preferences(women, men, women_preferences, "woman", "man")

    rank = {
        woman: {man: index for index, man in enumerate(women_preferences[woman])}
        for woman in women
    }
    next_index = {man: 0 for man in men}
    free_men: deque[Hashable] = deque(men)
    woman_partner: dict[Hashable, Hashable] = {}

    while free_men:
        man = free_men.popleft()
        if next_index[man] >= len(men_preferences[man]):
            continue
        woman = men_preferences[man][next_index[man]]
        next_index[man] += 1
        if woman not in woman_partner:
            woman_partner[woman] = man
        else:
            current = woman_partner[woman]
            if rank[woman][man] < rank[woman][current]:
                woman_partner[woman] = man
                free_men.append(current)
            else:
                free_men.append(man)

    return {man: woman for woman, man in woman_partner.items()}


def tsp_branch_and_bound(graph: Matrix, start: int = 0) -> tuple[Number, list[int]]:
    """Return exact ``(cost, cyclic_path)`` for small TSP instances.

    Branch-and-bound prunes only when a lower bound cannot beat the incumbent;
    correctness is exact, but worst-case time remains factorial. Space: O(n)
    recursion plus output.
    """
    n = _validate_square_matrix(graph)
    start = require_integer(start, "start")
    if not 0 <= start < n:
        raise ValueError("start out of range")
    for row in graph:
        for weight in row:
            if weight < 0:
                raise ValueError("tsp requires non-negative weights")
    if n == 1:
        return 0, [start, start]

    def finite(value: Number) -> bool:
        return not math.isinf(value)

    min_outgoing: list[float] = []
    for node in range(n):
        choices = [graph[node][j] for j in range(n) if j != node and finite(graph[node][j])]
        min_outgoing.append(min(choices) if choices else math.inf)

    best_cost: float = math.inf
    best_path: list[int] | None = None
    visited = [False] * n
    visited[start] = True

    def lower_bound(current: int, current_cost: Number) -> float:
        remaining = [node for node in range(n) if not visited[node]]
        if not remaining:
            return float(current_cost)
        next_min = min(
            (graph[current][node] for node in remaining if finite(graph[current][node])),
            default=math.inf,
        )
        return float(current_cost + next_min + sum(min_outgoing[node] for node in remaining))

    def search(path: list[int], current_cost: Number) -> None:
        nonlocal best_cost, best_path
        current = path[-1]
        remaining_count = n - len(path)
        if remaining_count == 0:
            back = graph[current][start]
            if finite(back):
                total = current_cost + back
                if total < best_cost:
                    best_cost = float(total)
                    best_path = path + [start]
            return
        if lower_bound(current, current_cost) >= best_cost:
            return

        neighbors = sorted(
            (node for node in range(n) if not visited[node] and finite(graph[current][node])),
            key=lambda node: (graph[current][node], node),
        )
        for node in neighbors:
            edge = graph[current][node]
            if current_cost + edge >= best_cost:
                continue
            visited[node] = True
            search(path + [node], current_cost + edge)
            visited[node] = False

    search([start], 0)
    if best_path is None:
        raise ValueError("no complete tour exists")
    return best_cost, best_path
