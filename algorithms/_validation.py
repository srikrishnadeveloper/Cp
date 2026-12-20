"""Shared validation helpers for canonical numeric algorithms."""

from __future__ import annotations

import math

Number = int | float


def reject_nan(value: Number, name: str) -> None:
    """Reject NaN, which cannot participate in ordering or additive optimization."""
    if isinstance(value, float) and math.isnan(value):
        raise ValueError(f"{name} cannot be NaN")
