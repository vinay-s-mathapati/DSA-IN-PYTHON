class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        duplicte = 0
        seen = set()
        missing = 0

        for num in nums:
            if num in seen:
                duplicate = num
            seen.add(num)
        for i in range(len(nums)+1):
            if i  not in seen:
                missing = i
        return [duplicate, missing]