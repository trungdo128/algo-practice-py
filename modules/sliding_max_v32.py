"""Module sliding_max (revision 32) for algo-practice-py."""


def window_sums(nums: list[int], k: int) -> list[int]:
    if k <= 0 or k > len(nums): return []
    s = sum(nums[:k])
    out = [s]
    for i in range(k, len(nums)):
        s += nums[i] - nums[i - k]
        out.append(s)
    return out
