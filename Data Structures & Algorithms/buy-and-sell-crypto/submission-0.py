class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        stack = [prices[0]]
        res = 0
        for i in range(len(prices)):
            if prices[i] < stack[-1]:
                stack.append(prices[i])
            res = max(res, prices[i]-stack[-1])
        return res


            