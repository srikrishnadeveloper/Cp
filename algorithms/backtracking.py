"""Canonical backtracking algorithms with pure return values."""

from __future__ import annotations

from typing import Iterable, TypeVar

from ._validation import require_integer

T = TypeVar("T")


def subsets(items: Iterable[T]) -> list[list[T]]:
    """Return all subsets in include/exclude backtracking order.

    Time: O(n 2^n) including output construction. Space: O(n) recursion stack.
    """
    values = list(items)
    result: list[list[T]] = []
    current: list[T] = []

    def backtrack(index: int) -> None:
        if index == len(values):
            result.append(current.copy())
            return
        current.append(values[index])
        backtrack(index + 1)
        current.pop()
        backtrack(index + 1)

    backtrack(0)
    return result


def permutations(items: Iterable[T]) -> list[list[T]]:
    """Return all permutations without mutating the caller's input.

    Time: O(n n!) including output construction. Space: O(n) recursion stack.
    """
    values = list(items)
    used = [False] * len(values)
    current: list[T] = []
    result: list[list[T]] = []

    def backtrack() -> None:
        if len(current) == len(values):
            result.append(current.copy())
            return
        for index, value in enumerate(values):
            if used[index]:
                continue
            used[index] = True
            current.append(value)
            backtrack()
            current.pop()
            used[index] = False

    backtrack()
    return result


def solve_n_queens(n: int) -> list[list[int]]:
    """Return all N-Queens placements as row-indexed column lists.

    Each solution uses ``solution[row] = column``. Time is exponential in the
    output/search tree; recursion space is O(n).
    """
    n = require_integer(n, "n")
    if n <= 0:
        raise ValueError("n must be positive")

    solutions: list[list[int]] = []
    columns: set[int] = set()
    diag_down: set[int] = set()  # row - col
    diag_up: set[int] = set()  # row + col
    placement: list[int] = []

    def backtrack(row: int) -> None:
        if row == n:
            solutions.append(placement.copy())
            return
        for col in range(n):
            down = row - col
            up = row + col
            if col in columns or down in diag_down or up in diag_up:
                continue
            columns.add(col)
            diag_down.add(down)
            diag_up.add(up)
            placement.append(col)
            backtrack(row + 1)
            placement.pop()
            diag_up.remove(up)
            diag_down.remove(down)
            columns.remove(col)

    backtrack(0)
    return solutions
