class Solution:
    def maxArea(self, height: list[int]) -> int:
        ans,l,r = 0,0,len(height)-1
        while l < r:
            area = (r-l) * min(height[l],height[r])
            ans = max(ans,area)
            if height[l] <= height[r]:
                l += 1
            else:
                r -= 1
        return ans