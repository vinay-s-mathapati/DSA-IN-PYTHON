class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        unique = (num for num, count in count.items() if count == 1)
        total = sum(unique)
        return total