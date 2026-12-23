class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)):
            l, r = i+1, len(nums)-1
            if nums[i] == nums[i-1] and i > 0:
                continue
            a = nums[i]
            while l < r:
                if nums[l] + nums[r] > - a:
                    r -= 1
                elif nums[l] + nums[r] < -a:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
                    
                    

        return res


        
            