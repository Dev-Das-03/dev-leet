class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        x = 0
        while x * x <= num:
            if num == x * x:
                return True
            x += 1
        return False