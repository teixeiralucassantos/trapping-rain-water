"""The trapping rain water problem, built from scratch: given a
row of bar heights, computes how much water would be trapped
between them after rain, via a two-pointer scan - at any given
position, the water trapped there is bounded by whichever side (so
far) has the lower tallest wall, since water would simply spill
over that lower side rather than being held back by the taller one."""

from __future__ import annotations

__all__ = ["trapped_water"]


def trapped_water(heights: list[int]) -> int:
    """The total units of water trapped between the bars described
    by `heights`.

    Two pointers start at both ends and move inward. At each step,
    whichever side currently has the smaller `max_height` is the
    side that's processed: that side's water level is fully
    determined already, because the *other* side is guaranteed to
    have an equal or taller wall somewhere between its own pointer
    and the far end (its own running max is already at least as
    tall), so nothing on the other side could ever lower the water
    level on this side below its own running max.
    """
    if not heights:
        return 0

    left, right = 0, len(heights) - 1
    left_max, right_max = 0, 0
    total = 0

    while left < right:
        if heights[left] < heights[right]:
            left_max = max(left_max, heights[left])
            total += left_max - heights[left]
            left += 1
        else:
            right_max = max(right_max, heights[right])
            total += right_max - heights[right]
            right -= 1

    return total
