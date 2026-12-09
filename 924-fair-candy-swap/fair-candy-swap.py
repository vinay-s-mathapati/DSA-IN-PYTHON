class Solution:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        sumA = sum(aliceSizes)
        sumB = sum(bobSizes)

        diff = sumA - sumB
        setA = set(aliceSizes)

        for y in bobSizes:
            x = y + diff // 2
            if x in setA:
                return [x, y]
           