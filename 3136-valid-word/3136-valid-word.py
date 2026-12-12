class Solution:
    def isValid(self, word: str) -> bool:
        a = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
        v = "AEIOUaeiou"
        c = "BCDFGHJKLMNPQRSTVWXYZbcdfghjklmnpqrstvwxyz"
        v1,c1 = 0,0
        if len(word) < 3:
            return False
        for i in word:
            if i not in a:
                return False
            if i in v:
                v1 += 1
            elif i in c:
                c1 += 1
        if v1 == 0 or c1 == 0:
            return False
        else:
            return True