class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        freq = {}
        for num in s:

            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        values = list(freq.values())
        if len((set(values))) == 1:
            return True
        return False


