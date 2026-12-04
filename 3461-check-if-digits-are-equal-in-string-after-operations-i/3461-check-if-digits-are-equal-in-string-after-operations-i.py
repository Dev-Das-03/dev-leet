class Solution:
    def hasSameDigits(self, s: str) -> bool:
        while len(s) > 2:
            a = ""
            for i in range(len(s)-1):
                a = a + str((int(s[i])+int(s[i+1])) % 10)
            s = a
        if s[0] == s[1]:
            return True
        else:
            return False