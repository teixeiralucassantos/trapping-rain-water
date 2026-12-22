import random

from trapping_rain_water import trapped_water


def _brute_force(heights: list[int]) -> int:
    n = len(heights)
    total = 0
    for i in range(n):
        left_max = max(heights[: i + 1])
        right_max = max(heights[i:])
        total += min(left_max, right_max) - heights[i]
    return total


class TestTrappedWater:
    def test_the_classic_leetcode_example(self):
        assert trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6

    def test_another_known_example(self):
        assert trapped_water([4, 2, 0, 3, 2, 5]) == 9

    def test_an_empty_list_traps_nothing(self):
        assert trapped_water([]) == 0

    def test_a_single_bar_traps_nothing(self):
        assert trapped_water([5]) == 0

    def test_a_monotonically_increasing_list_traps_nothing(self):
        assert trapped_water([1, 2, 3, 4, 5]) == 0

    def test_a_monotonically_decreasing_list_traps_nothing(self):
        assert trapped_water([5, 4, 3, 2, 1]) == 0

    def test_a_flat_list_traps_nothing(self):
        assert trapped_water([3, 3, 3, 3]) == 0

    def test_a_simple_valley_between_two_equal_walls(self):
        assert trapped_water([3, 0, 3]) == 3


class TestRandomStressAgainstBruteForce:
    def test_many_random_height_profiles_match_a_direct_per_position_brute_force(self):
        """The core correctness property: the two-pointer scan's
        total must match a brute-force reference that computes,
        for every position independently, min(left_max, right_max)
        - heights[i] by scanning outward in both directions - the
        only way to be confident the two-pointer approach's
        shortcut (processing whichever side has the smaller running
        max) never over- or under-counts trapped water."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(0, 20)
            heights = [rng.randint(0, 10) for _ in range(n)]
            assert trapped_water(heights) == _brute_force(heights)
