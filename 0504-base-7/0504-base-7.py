class Solution:
    def convertToBase7(self, num: int) -> str:
        ans = ""
        if num < 0:
            sign = "-"
        elif num == 0:
            return "0"
        else:
            sign = ""
        num = abs(num)
        while num > 0:
            dig = num % 7
            ans = str(dig) + ans
            num //= 7
        return sign + ans