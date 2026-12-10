class Solution:
    def findLucky(self, arr: list[int]) -> int:
        freq = [0] * 501
        for num in arr:
            freq[num] += 1
        lucky = -1
        for i in range(1, 501):
            if freq[i] == i:
                lucky = i
        return lucky