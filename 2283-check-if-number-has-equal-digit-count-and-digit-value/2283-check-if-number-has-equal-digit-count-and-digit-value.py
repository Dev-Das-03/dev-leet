class Solution:
    def digitCount(self, num: str) -> bool:
        l = list(num)
        for i in range(len(l)):
            if l.count(str(i)) != int(l[i]):
                return False
        return True