class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        # x = 0
        # while x * x <= num:
        #     if num == x * x:
        #         return True
        #     x += 1
        # return False
        l = 0
        r = num
        while l <= r:
            m = l+(r-l)//2
            if m*m == num:
                return True
            elif m*m < num:
                l = m + 1
            else:
                r = m - 1
        return False