class Solution:
    def sdnumbers(self,n):
        c = n
        while n > 0:
            if n%10 == 0:
                return False
            elif c % (n % 10) != 0:
                return False
            else:
                n //= 10
        return True
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        ans = []
        for i in range(left,right+1):
            if self.sdnumbers(i) == True:
                ans.append(i)
        return ans