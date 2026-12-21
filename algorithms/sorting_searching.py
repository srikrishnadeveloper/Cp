"""Canonical sorting, searching, and divide-and-conquer algorithms.

All functions are pure: they return new results instead of mutating caller input
unless the docstring explicitly says otherwise.
"""

from __future__ import annotations

import math
from typing import Iterable, Sequence, TypeVar

from ._validation import require_integer

T = TypeVar("T")
Number = int | float
Point = tuple[Number, Number]


def insertion_sort(values: Iterable[T]) -> list[T]:
    """Return a sorted copy of *values* using insertion sort.

    Time: O(n^2) worst/average, O(n) best for nearly sorted input.
    Space: O(n) for the returned copy, O(1) auxiliary while sorting.
    """
    result = list(values)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and key < result[j]:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def merge_sort(values: Iterable[T]) -> list[T]:
    """Return a sorted copy using stable merge sort.

    Time: O(n log n). Space: O(n).
    """
    arr = list(values)
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def binary_search(sorted_values: Sequence[T], target: T) -> int:
    """Return an index of *target* in sorted order, or -1 when absent.

    If duplicates exist, any matching index may be returned.
    Time: O(log n). Space: O(1).
    """
    low = 0
    high = len(sorted_values) - 1
    while low <= high:
        mid = (low + high) // 2
        value = sorted_values[mid]
        if value == target:
            return mid
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def counting_inversions(values: Iterable[T]) -> int:
    """Count pairs ``i < j`` with ``values[i] > values[j]``.

    Uses merge sort bookkeeping. Time: O(n log n). Space: O(n).
    """
    arr = list(values)

    def sort_count(part: list[T]) -> tuple[list[T], int]:
        if len(part) <= 1:
            return part, 0
        mid = len(part) // 2
        left, left_count = sort_count(part[:mid])
        right, right_count = sort_count(part[mid:])
        merged: list[T] = []
        split_count = 0
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                split_count += len(left) - i
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, left_count + right_count + split_count

    return sort_count(arr)[1]


def kth_largest(values: Iterable[T], k: int) -> T:
    """Return the kth largest value using quickselect partitioning.

    ``k`` is 1-based. Average time: O(n); worst time: O(n^2).
    Space: O(n) per partitioning copy in this educational implementation.
    """
    arr = list(values)
    k = require_integer(k, "k")
    if not 1 <= k <= len(arr):
        raise ValueError("k must satisfy 1 <= k <= len(values)")
    target = len(arr) - k

    def select(lo: int, hi: int) -> T:
        while True:
            if lo == hi:
                return arr[lo]
            pivot = arr[(lo + hi) // 2]
            i, j = lo, hi
            while i <= j:
                while arr[i] < pivot:
                    i += 1
                while arr[j] > pivot:
                    j -= 1
                if i <= j:
                    arr[i], arr[j] = arr[j], arr[i]
                    i += 1
                    j -= 1
            if target <= j:
                hi = j
            elif target >= i:
                lo = i
            else:
                return arr[target]

    return select(0, len(arr) - 1)


def closest_pair(points: Iterable[Point]) -> tuple[float, Point, Point]:
    """Return ``(distance, point_a, point_b)`` for the closest pair.

    Uses the standard divide-and-conquer strip scan.
    Time: O(n log n). Space: O(n).
    """
    raw: list[Point] = []
    for point in points:
        coordinates = tuple(point)
        if len(coordinates) != 2:
            raise ValueError("closest_pair requires two-dimensional points")
        try:
            finite = all(math.isfinite(coordinate) for coordinate in coordinates)
        except TypeError:
            finite = False
        if not finite:
            raise ValueError("closest_pair coordinates must be finite numbers")
        raw.append((coordinates[0], coordinates[1]))
    if len(raw) < 2:
        raise ValueError("closest_pair requires at least two points")

    indexed = list(enumerate(raw))
    px = sorted(indexed, key=lambda item: (item[1][0], item[1][1], item[0]))
    py = sorted(indexed, key=lambda item: (item[1][1], item[1][0], item[0]))

    def dist(a: Point, b: Point) -> float:
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def brute(items: list[tuple[int, Point]]) -> tuple[float, Point, Point]:
        best = (math.inf, items[0][1], items[1][1])
        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                d = dist(items[i][1], items[j][1])
                if d < best[0]:
                    best = (d, items[i][1], items[j][1])
        return best

    def better(
        left: tuple[float, Point, Point], right: tuple[float, Point, Point]
    ) -> tuple[float, Point, Point]:
        return left if left[0] <= right[0] else right

    def rec(
        x_items: list[tuple[int, Point]], y_items: list[tuple[int, Point]]
    ) -> tuple[float, Point, Point]:
        n = len(x_items)
        if n <= 3:
            return brute(x_items)

        mid = n // 2
        mid_x = x_items[mid][1][0]
        left_x = x_items[:mid]
        right_x = x_items[mid:]
        left_ids = {idx for idx, _ in left_x}
        left_y = [item for item in y_items if item[0] in left_ids]
        right_y = [item for item in y_items if item[0] not in left_ids]

        best = better(rec(left_x, left_y), rec(right_x, right_y))
        strip = [item for item in y_items if abs(item[1][0] - mid_x) < best[0]]
        for i in range(len(strip)):
            for j in range(i + 1, min(i + 8, len(strip))):
                d = dist(strip[i][1], strip[j][1])
                if d < best[0]:
                    best = (d, strip[i][1], strip[j][1])
        return best

    return rec(px, py)
