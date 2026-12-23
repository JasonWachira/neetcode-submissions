class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        res.append(max(nums[0:k]))
        l = 1
        for i in range(k, len(nums)):
            res.append(max(nums[l:i+1]))
            l += 1
        return res