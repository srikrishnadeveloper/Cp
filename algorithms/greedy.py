"""Canonical greedy algorithms."""

from __future__ import annotations

import heapq
from dataclasses import dataclass
from typing import Hashable, Mapping

from ._validation import reject_nan

Number = int | float


@dataclass(frozen=True)
class _HuffmanNode:
    weight: Number
    symbol: Hashable | None = None
    left: "_HuffmanNode | None" = None
    right: "_HuffmanNode | None" = None

    @property
    def is_leaf(self) -> bool:
        return self.left is None and self.right is None


def huffman_codes(frequencies: Mapping[Hashable, Number]) -> dict[Hashable, str]:
    """Return prefix-free Huffman codes for symbol frequencies.

    A single-symbol input receives the conventional one-bit code ``"0"``.
    Time: O(n log n). Space: O(n).
    """
    if not frequencies:
        return {}
    if any(weight < 0 for weight in frequencies.values()):
        raise ValueError("frequencies must be non-negative")
    for weight in frequencies.values():
        reject_nan(weight, "frequency")

    heap: list[tuple[Number, int, _HuffmanNode]] = []
    counter = 0
    for symbol, weight in frequencies.items():
        heapq.heappush(heap, (weight, counter, _HuffmanNode(weight=weight, symbol=symbol)))
        counter += 1

    if len(heap) == 1:
        return {heap[0][2].symbol: "0"}  # type: ignore[dict-item]

    while len(heap) > 1:
        weight_a, _, node_a = heapq.heappop(heap)
        weight_b, _, node_b = heapq.heappop(heap)
        merged = _HuffmanNode(weight=weight_a + weight_b, left=node_a, right=node_b)
        heapq.heappush(heap, (merged.weight, counter, merged))
        counter += 1

    root = heap[0][2]
    codes: dict[Hashable, str] = {}

    def walk(node: _HuffmanNode, prefix: str) -> None:
        if node.is_leaf:
            codes[node.symbol] = prefix  # type: ignore[index]
            return
        assert node.left is not None and node.right is not None
        walk(node.left, prefix + "0")
        walk(node.right, prefix + "1")

    walk(root, "")
    return codes


def weighted_code_length(
    frequencies: Mapping[Hashable, Number], codes: Mapping[Hashable, str]
) -> Number:
    """Return sum(symbol frequency × code length), useful for optimality tests."""
    if set(frequencies) != set(codes):
        raise ValueError("frequencies and codes must cover the same symbols")
    for weight in frequencies.values():
        reject_nan(weight, "frequency")
    return sum(frequencies[symbol] * len(codes[symbol]) for symbol in frequencies)
