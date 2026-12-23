class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)-1
        while left <= right:

            mid = (left + right) // 2
            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]: # if the left segment is sorted
                l, r = left, mid       # binary search it
                while l <= r:
                    m = (l+r) // 2
                    if nums[m] > target:
                        r = m - 1
                    elif nums[m] < target:
                        l = m + 1
                    else:
                        return m
                left = mid + 1  # if the target isn't in left segment,try r

            else:               # if the right segment is sorted
                l, r = mid, right                
                while l <= r:
                    m = (l+r) // 2
                    if nums[m] > target:
                        r = m - 1
                    elif nums[m] < target:
                        l = m + 1
                    else:
                        return m
                right = mid - 1
        return -1