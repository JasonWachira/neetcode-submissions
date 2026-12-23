class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        res = []

        for i in range(len(nums)):
            if i == 0:
                prefix[i] = 1
                continue
            prefix[i] = prefix[i-1] * nums[i-1]
        j = len(nums) -1
        for n in range(j, -1, -1):
            if n == j:
                continue
            suffix[n] = suffix[n+1] * nums[n+1]
        for k in range(len(nums)):
            res.append(prefix[k] * suffix[k])
        return res