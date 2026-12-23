class Solution:
    def trap(self, height: List[int]) -> int:
        amount = 0
        for i in range(1, len(height) - 1):
            max_l = max(height[:i])
            max_r = max(height[i+1:])
            water = min(max_l, max_r)
            if water > height[i]:
                amount += water-height[i]
        return amount
            