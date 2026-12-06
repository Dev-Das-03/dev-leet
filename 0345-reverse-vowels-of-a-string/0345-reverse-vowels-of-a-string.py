class Solution:
    def vowels(self, s):
        if (
            s.lower() == "a"
            or s.lower() == "e"
            or s.lower() == "i"
            or s.lower() == "o"
            or s.lower() == "u"
        ):
            return True
        else:
            return False

    def reverseVowels(self, s: str) -> str:
        s = list(s)
        l, r = 0, len(s) - 1
        while l < r:
            if self.vowels(s[l]) and self.vowels(s[r]):
                s[l], s[r] = s[r], s[l]
                l += 1
                r -= 1
            elif not self.vowels(s[l]) and not self.vowels(s[r]):
                l += 1
                r -= 1
            elif self.vowels(s[l]) and not self.vowels(s[r]):
                r -= 1
            else:
                l += 1
        return "".join(s)
