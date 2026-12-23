class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = str(s.lower().split(" "))
        l = 0
        r = len(new_s) - 1
        while l<r:
            while l<r and not self.alphaNum(new_s[l]):
                l+=1
            while r>l and not self.alphaNum(new_s[r]):
                r-=1
            if new_s[r] != new_s[l]:
                return False
            l, r = l+1, r-1
        return True
    def alphaNum(self, c):
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))