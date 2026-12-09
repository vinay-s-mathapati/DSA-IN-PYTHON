class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        maxi = 0
        for i in range(len(nums)-2):
            if nums[i] == nums[i+1] or nums[i] == nums[i+2]:
                return nums[i]
                i += 1
        return nums[-1]

