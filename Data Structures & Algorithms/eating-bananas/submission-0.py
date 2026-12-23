import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        min_k = right
        while left <= right:
            k = left + ((right - left) // 2)
            time = 0

            # try using the rate on each and check if total time < h
            for pile in piles:
                time += math.ceil(pile / k)
            if time <= h:
                min_k = min(min_k, k)
                right = k-1
            else:
                left = k+1
        return min_k