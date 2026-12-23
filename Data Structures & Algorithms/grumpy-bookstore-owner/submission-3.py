class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        base = 0
        for i in range(len(customers)):
            if grumpy[i] == 0:
                base += customers[i]

        s = 0
        for i in range(minutes):
            if grumpy[i] == 1:
                s += customers[i]
        l = 0
        max_s = s
        for r in range(minutes, len(customers)):
            if grumpy[r] == 1:
                s += customers[r]
            if grumpy[l] == 1:
                s -= customers[l]
            max_s = max(s, max_s)
            l += 1
        return base + max_s