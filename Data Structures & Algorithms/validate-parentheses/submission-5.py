class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {
            '(':')',
            '[': ']',
            '{':'}'
        }
        for i in range(len(s)):
            if s[i] in hashmap:
                stack.append(s[i])
            else:
                if stack:
                    popped = stack.pop()
                    if hashmap[popped] == s[i]:
                        continue
                    else:
                        return False
                else:
                    return False
        if stack:
            return False
        return True