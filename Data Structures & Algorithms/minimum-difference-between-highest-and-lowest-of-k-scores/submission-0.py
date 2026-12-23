class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        min_d = float("inf")
        for r in range(k-1, len(nums)):
            diff = nums[r] - nums[r+1-k]
            min_d = min(min_d, diff)
        return min_d