class Solution:
    def countDigits(self, num: int) -> int:
        copy = num
        c = 0
        while num > 0:
            if num % 10 != 0:
                if copy % (num % 10) == 0:
                    c += 1
            num //= 10
        return c