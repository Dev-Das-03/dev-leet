class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans = []
        for f in range(len(nums)):
            if f > 0 and nums[f] == nums[f-1]:
                continue
            l = f + 1
            r = len(nums)-1
            while l < r:
                if nums[f] + nums[l] + nums[r] < 0:
                    l += 1
                elif nums[f] + nums[l] + nums[r] > 0:
                    r -= 1
                else:
                    ans.append([nums[f],nums[l],nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
        return ans