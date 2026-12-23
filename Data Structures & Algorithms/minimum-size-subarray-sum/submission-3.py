class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        res = float("inf")
        window_sum = 0
        for r in range(len(nums)):
            window_sum += nums[r]
            while window_sum >= target:                
                window_sum -= nums[l]
                res = min(res, r+1-l)
                l += 1
            
        if res == float("inf"):
            return 0
        return res