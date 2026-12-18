"""Legacy-compatible backtracking examples.

Canonical implementations live in `algorithms.backtracking`.
"""

from algorithms import permutations, solve_n_queens, subsets


def generate_subsets(features):
    return subsets(features)


if __name__ == "__main__":
    print("subsets:", generate_subsets(["A", "B", "C"]))
    print("permutations of ABC:", permutations(["A", "B", "C"]))
    print("4-queens solutions:", solve_n_queens(4))
