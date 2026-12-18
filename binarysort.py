"""Legacy-compatible example for insertion sort and binary search.

Canonical implementations live in `algorithms.sorting_searching`.
"""

from algorithms import binary_search, insertion_sort


def insertionsort(arr):
    """Return a sorted copy; kept for the legacy camel-case-free script name."""
    return insertion_sort(arr)


def binarysearch(arr, target):
    """Return the index of target in sorted arr, or -1."""
    return binary_search(arr, target)


if __name__ == "__main__":
    values = insertion_sort([23, 2, 43, 44, 4])
    print("sorted:", values)
    print("index of 43:", binarysearch(values, 43))
