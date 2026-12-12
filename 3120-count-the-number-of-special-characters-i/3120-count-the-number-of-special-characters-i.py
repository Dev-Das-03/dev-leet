class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        word = set(word)
        c = 0
        for i in word:
            if i.upper() in word and i.lower() in word:
                c += 1
        return c//2
        