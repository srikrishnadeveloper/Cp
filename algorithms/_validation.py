"""Shared validation helpers for canonical numeric algorithms."""

from __future__ import annotations

import math
from numbers import Integral

Number = int | float


def reject_nan(value: Number, name: str) -> None:
    """Reject NaN, which cannot participate in ordering or additive optimization."""
    if isinstance(value, float) and math.isnan(value):
        raise ValueError(f"{name} cannot be NaN")


def require_integer(value: int, name: str) -> int:
    """Return an integral value or raise ValueError for malformed numeric input."""
    if isinstance(value, bool) or not isinstance(value, Integral):
        raise ValueError(f"{name} must be an integer")
    return int(value)
