"""Canonical dynamic-programming and topological-order algorithms."""

from __future__ import annotations

import math
from bisect import bisect_left
from collections import deque
from typing import Iterable, Sequence

from ._validation import reject_nan, require_integer

Number = int | float


def min_cost_path(grid: Sequence[Sequence[Number]]) -> Number:
    """Return the minimum cost from top-left to bottom-right moving right/down.

    Time: O(mn). Space: O(n).
    """
    if not grid or not grid[0]:
        raise ValueError("grid must be non-empty")
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("grid rows must all have the same length")

    for row in grid:
        for cost in row:
            reject_nan(cost, "grid cost")

    dp = list(grid[0])
    for col in range(1, width):
        dp[col] += dp[col - 1]
    for row in grid[1:]:
        dp[0] += row[0]
        for col in range(1, width):
            dp[col] = row[col] + min(dp[col - 1], dp[col])
    return dp[-1]


def longest_increasing_subsequence_length(values: Iterable[Number]) -> int:
    """Return the strict LIS length using patience sorting.

    Time: O(n log n). Space: O(n).
    """
    tails: list[Number] = []
    for value in values:
        index = bisect_left(tails, value)
        if index == len(tails):
            tails.append(value)
        else:
            tails[index] = value
    return len(tails)


def longest_palindromic_subsequence_length(text: str) -> int:
    """Return the LPS length using interval dynamic programming.

    Time: O(n^2). Space: O(n^2) in this readability-first implementation.
    """
    n = len(text)
    if n == 0:
        return 0
    dp = [[0] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 1
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if text[i] == text[j]:
                dp[i][j] = 2 if length == 2 else dp[i + 1][j - 1] + 2
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    return dp[0][n - 1]


def knapsack_01(
    weights: Sequence[int], values: Sequence[Number], capacity: int
) -> tuple[Number, list[int]]:
    """Return ``(best_value, selected_indices)`` for 0/1 knapsack.

    Time: O(nW), where W is the numeric capacity. Space: O(nW) because the
    table is retained for exact reconstruction. This is pseudo-polynomial, not
    polynomial in the bit-length of W.
    """
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    if capacity < 0 or int(capacity) != capacity:
        raise ValueError("capacity must be a non-negative integer")
    if any(w < 0 or int(w) != w for w in weights):
        raise ValueError("weights must be non-negative integers")
    for value in values:
        reject_nan(value, "knapsack value")

    capacity = int(capacity)
    n = len(weights)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    for item in range(1, n + 1):
        weight = int(weights[item - 1])
        value = values[item - 1]
        for cap in range(capacity + 1):
            skip = dp[item - 1][cap]
            take = value + dp[item - 1][cap - weight] if weight <= cap else -math.inf
            dp[item][cap] = max(skip, take)

    selected: list[int] = []
    cap = capacity
    for item in range(n, 0, -1):
        if dp[item][cap] != dp[item - 1][cap]:
            selected.append(item - 1)
            cap -= int(weights[item - 1])
    selected.reverse()
    return dp[n][capacity], selected


def course_order(
    num_courses: int, prerequisites: Iterable[tuple[int, int]]
) -> list[int] | None:
    """Return a topological course order, or None when a cycle exists.

    Each pair ``(course, prerequisite)`` means *prerequisite* must be taken
    before *course*. Time: O(V + E). Space: O(V + E).
    """
    num_courses = require_integer(num_courses, "num_courses")
    if num_courses < 0:
        raise ValueError("num_courses must be non-negative")
    graph: list[list[int]] = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, prerequisite in prerequisites:
        course = require_integer(course, "course id")
        prerequisite = require_integer(prerequisite, "prerequisite id")
        if not (0 <= course < num_courses) or not (0 <= prerequisite < num_courses):
            raise ValueError("course ids must be in range")
        graph[prerequisite].append(course)
        indegree[course] += 1

    queue = deque(index for index, degree in enumerate(indegree) if degree == 0)
    order: list[int] = []
    while queue:
        course = queue.popleft()
        order.append(course)
        for dependent in graph[course]:
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                queue.append(dependent)
    return order if len(order) == num_courses else None


def can_finish_courses(num_courses: int, prerequisites: Iterable[tuple[int, int]]) -> bool:
    """Return True when all courses can be completed without a cycle."""
    return course_order(num_courses, prerequisites) is not None
