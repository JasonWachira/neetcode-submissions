class Solution:
    def trap(self, height: List[int]) -> int:
        max_l = [0] * len(height)
        max_r = [0] * len(height)
        amount = 0
        for i in range(1, len(height)):
            if height[i - 1] > max_l[i - 1]:
                max_l[i] = height[i - 1]
            else:
                max_l[i] = max_l[i - 1]

        for i in range(len(height) - 2, -1, -1):
            if height[i + 1] > max_r[i + 1]:
                max_r[i] = height[i + 1]
            else:
                max_r[i] = max_r[i + 1]

        for i in range(1, len(height)):
            water = min(max_l[i], max_r[i])
            if water > height[i]:
                amount += water - height[i]
        return amount