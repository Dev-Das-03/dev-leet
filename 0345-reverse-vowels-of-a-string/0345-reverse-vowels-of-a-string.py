class Solution:
    # def vowels(self, s):
    #     if (
    #         s.lower() == "a"
    #         or s.lower() == "e"
    #         or s.lower() == "i"
    #         or s.lower() == "o"
    #         or s.lower() == "u"
    #     ):
    #         return True
    #     else:
    #         return False

    def reverseVowels(self, s: str) -> str:
        s = list(s)
        l, r = 0, len(s) - 1
        vowels = list("AEIOUaeiou")
        while l < r:
            if s[l] in vowels and s[r] in vowels:
                s[l], s[r] = s[r], s[l]
                l += 1
                r -= 1
            elif s[l] not in vowels and s[r] not in vowels:
                l += 1
                r -= 1
            elif s[l] in vowels and s[r] not in vowels:
                r -= 1
            else:
                l += 1
        return "".join(s)
