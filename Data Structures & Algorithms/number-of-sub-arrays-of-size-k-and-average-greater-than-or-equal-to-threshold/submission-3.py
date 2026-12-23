class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        s = sum(arr[:k])

        number = 0
        if s // k >= threshold:
            number += 1
        l = 0
        for r in range(k, len(arr)):
            s += arr[r] - arr[l]
            if s // k >= threshold:
                number += 1
            l += 1
        return number