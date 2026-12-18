#!/usr/bin/env python3
"""Small deterministic showcase of the canonical algorithm layer."""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from algorithms import (
    bipartite_matching,
    closest_pair,
    counting_inversions,
    course_order,
    dijkstra_naive,
    edmonds_karp,
    huffman_codes,
    knapsack_01,
    kruskal_mst,
    longest_increasing_subsequence_length,
    longest_palindromic_subsequence_length,
    prim_mst,
    solve_n_queens,
    stable_matching,
    tsp_branch_and_bound,
    weighted_code_length,
)


def main() -> None:
    print("CANONICAL ALGORITHM SHOWCASE")
    print("sorting/geometry")
    print("  inversions [7,5,3,1] ->", counting_inversions([7, 5, 3, 1]))
    distance, a, b = closest_pair([(0, 0), (10, 10), (2, 1), (30, 1)])
    print(f"  closest pair -> {a} to {b}, distance {distance:.3f}")

    print("dynamic programming / backtracking")
    print("  LIS [10,9,2,5,3,7,101,18] ->", longest_increasing_subsequence_length([10, 9, 2, 5, 3, 7, 101, 18]))
    print("  LPS BBABCBCAB ->", longest_palindromic_subsequence_length("BBABCBCAB"))
    print("  knapsack W=50 ->", knapsack_01([10, 20, 30], [60, 100, 120], 50))
    print("  course order ->", course_order(4, [(1, 0), (2, 0), (3, 1), (3, 2)]))
    print("  4-queens solutions ->", len(solve_n_queens(4)))

    print("graphs / flows / matching")
    dense = [
        [0, 2, 0, 6, 0],
        [2, 0, 3, 8, 5],
        [0, 3, 0, 0, 7],
        [6, 8, 0, 0, 9],
        [0, 5, 7, 9, 0],
    ]
    print("  Prim MST weight ->", sum(edge[2] for edge in prim_mst(dense)))
    kruskal_edges = [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]
    print("  Kruskal MST weight ->", sum(edge[2] for edge in kruskal_mst(4, kruskal_edges)))
    print("  Dijkstra distances ->", dijkstra_naive([[0, 4, 0], [4, 0, 2], [0, 2, 0]], 0))
    print("  bipartite matching ->", bipartite_matching({"u1": ["v1", "v2"], "u2": ["v1"], "u3": ["v2"]}))

    capacity = {
        "s": {"v1": 16, "v2": 13},
        "v1": {"v3": 12},
        "v2": {"v1": 4, "v4": 14},
        "v3": {"v2": 9, "t": 20},
        "v4": {"v3": 7, "t": 4},
        "t": {},
    }
    print("  Edmonds-Karp max flow ->", edmonds_karp(capacity, "s", "t"))

    men = {"m1": ["w1", "w2"], "m2": ["w2", "w1"]}
    women = {"w1": ["m1", "m2"], "w2": ["m2", "m1"]}
    print("  stable matching ->", stable_matching(men, women))

    inf = math.inf
    tsp_graph = [
        [inf, 4, 2, 5],
        [4, inf, 1, 3],
        [2, 1, inf, 6],
        [5, 3, 6, inf],
    ]
    cost, path = tsp_branch_and_bound(tsp_graph)
    print("  exact TSP ->", cost, "path", path)

    frequencies = {"a": 5, "b": 9, "c": 12, "d": 13, "e": 16, "f": 45}
    codes = huffman_codes(frequencies)
    print("  Huffman weighted length ->", weighted_code_length(frequencies, codes), "codes", codes)


if __name__ == "__main__":
    main()
