class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letterS = {}
        letterT = {}

        for letter in s:
            if letter in letterS:
                letterS[letter] += 1
                continue
            letterS[letter] = 1
        for i in t:
            if i in letterT:
                letterT[i] += 1
                continue
            letterT[i] = 1
        
        if letterS == letterT:
            return True
        return False