class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = list(s.split(" "))
        i = 0
        while i < len(s):
            if s[i] == "":
                s.pop(i)
            else:
                i += 1
        return len(s[-1])