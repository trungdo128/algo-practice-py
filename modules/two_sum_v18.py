"""Module two_sum (revision 18) for algo-practice-py."""


def two_sum_indices(nums: list[int], target: int) -> tuple[int, int] | None:
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen: return (seen[target - x], i)
        seen[x] = i
    return None
