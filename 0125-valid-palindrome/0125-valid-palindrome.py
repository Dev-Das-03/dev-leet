class Solution:
    def isPalindrome(self, s: str) -> bool:
        x = []
        se = list("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789")
        for i in s:
            if i in se:
                x.append(i)
        s = ("".join(x)).upper()
        if s[::-1] == s:
            return True
        else:
            return False