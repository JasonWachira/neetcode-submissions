class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charMap = {}
        l = 0
        res = 0
        for r in range(len(s)):
            if s[r] not in charMap:
                charMap[s[r]] = 1
            else:
                charMap[s[r]] += 1
            length = r+1-l
            maxc = max(list(charMap.values()))
            if length - maxc > k:
                charMap[s[l]] -= 1
                l += 1
                length-=1
            res = max(length, res)
            
        return res
                
