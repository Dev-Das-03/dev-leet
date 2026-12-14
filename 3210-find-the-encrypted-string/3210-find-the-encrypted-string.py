class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        ans = ""
        for i in range(len(s)):
            ind = (i + k) % len(s)
            ans = ans + s[ind]
        return ans