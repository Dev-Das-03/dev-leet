class Solution:
    def arrangeCoins(self, n: int) -> int:
        ans,i = 0,1
        while n >= i:
            n -= i
            i += 1
            ans += 1
        return ans