class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        q = collections.deque()
        l = r = 0
        while r < len(nums):
            if q and q[0] < r - k + 1:
                q.popleft()
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            
            q.append(r)
            if r >= k - 1:
                res.append(nums[q[0]])
            r += 1
        return res