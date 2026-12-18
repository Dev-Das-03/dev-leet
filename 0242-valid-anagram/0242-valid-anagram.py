class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s,t = list(s),list(t)
        i = 0
        if len(s) != len(t):
            return False
        while i < len(s):
            if s[i] not in t:
                return False
            else:
                t.remove(s[i])
                s.pop(i)
        return True