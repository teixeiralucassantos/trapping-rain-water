# trapping-rain-water

The trapping rain water problem, built entirely from scratch: given
a row of bar heights, computes how much water would be trapped
between them after rain, via a two-pointer scan in O(n) time and
O(1) extra space.

## Decisions worth knowing

- **The water level at any position is bounded by the *shorter* of
  the tallest wall to its left and the tallest wall to its right**
  - water simply spills over whichever side is lower, so that side
  is always the limiting factor, never the taller one. This is the
  entire physical insight the algorithm exploits.
- **At each step, the two-pointer scan processes whichever side
  currently has the smaller running maximum, and only that side.**
  This is safe because the *other* side is guaranteed to have a
  wall at least as tall somewhere between its own pointer and the
  far end (its own running max already proves it) - so nothing on
  the other side could ever come along and lower this side's water
  level below what's already known. That's what lets the scan
  finalize each position's contribution immediately, without
  needing to precompute full left-max and right-max arrays first.
- **Degenerate profiles are handled by the same logic, with no
  special-casing**: a monotonically increasing or decreasing
  profile, or a perfectly flat one, naturally traps zero water
  under this formula, since there's never a position where both
  the left and right running maxima exceed the current height.

## Usage

```python
from trapping_rain_water import trapped_water

trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])  # 6
trapped_water([4, 2, 0, 3, 2, 5])                    # 9
```

## Tests

`pytest` (9 tests) plus an end-to-end demo: the classic elevation-
map example with an ASCII visualization, a building-heights
scenario, degenerate monotonic and flat profiles, and 400 random
height profiles all matching a direct brute-force per-position
reference.

- `test_many_random_height_profiles_match_a_direct_per_position_brute_force`
  and the demo's larger-scale version are the strongest available
  correctness checks - confirming the two-pointer shortcut (always
  processing the side with the smaller running max) never over- or
  under-counts compared to literally computing
  `min(left_max, right_max) - height` at every position
  independently.

## Known limitations

- Assumes each bar has width 1 and the heights list represents a
  single 1D cross-section; this does not model a full 2D terrain
  (trapping water across a 2D height map is a meaningfully
  different, more complex problem requiring a different approach,
  typically a priority-queue-based boundary scan).
- Heights are assumed non-negative; negative "heights" have no
  physical meaning in this model and are not validated against.
