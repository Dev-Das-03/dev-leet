class Solution:
    def signFunc(self,x):
        if x > 0:
            return 1
        elif x == 0:
            return 0
        else:
            return -1
    def arraySign(self, nums: list[int]) -> int:
        ans = 1
        l,r = 0,len(nums)-1
        while l <= r:
            if l != r:
                ans *= nums[l] * nums[r]
            else:
                ans *= nums[l]
            l += 1
            r -=1
        return self.signFunc(ans)