"""Canonical, tested algorithm implementations for the CP study archive."""

from .backtracking import permutations, solve_n_queens, subsets
from .dynamic_programming import (
    can_finish_courses,
    course_order,
    knapsack_01,
    longest_increasing_subsequence_length,
    longest_palindromic_subsequence_length,
    min_cost_path,
)
from .graphs import (
    bipartite_matching,
    dijkstra_naive,
    edmonds_karp,
    kruskal_mst,
    prim_mst,
    stable_matching,
    tsp_branch_and_bound,
)
from .greedy import huffman_codes, weighted_code_length
from .sorting_searching import (
    binary_search,
    closest_pair,
    counting_inversions,
    insertion_sort,
    kth_largest,
    merge_sort,
)

__all__ = [
    "binary_search",
    "bipartite_matching",
    "can_finish_courses",
    "closest_pair",
    "counting_inversions",
    "course_order",
    "dijkstra_naive",
    "edmonds_karp",
    "huffman_codes",
    "insertion_sort",
    "knapsack_01",
    "kruskal_mst",
    "kth_largest",
    "longest_increasing_subsequence_length",
    "longest_palindromic_subsequence_length",
    "merge_sort",
    "min_cost_path",
    "permutations",
    "prim_mst",
    "solve_n_queens",
    "stable_matching",
    "subsets",
    "tsp_branch_and_bound",
    "weighted_code_length",
]
