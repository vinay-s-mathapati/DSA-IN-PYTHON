class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        freq1 = {}
        freq2 = {}

        for ch in word1:
            freq1[ch] = freq1.get(ch, 0) + 1
        
        for ch in word2:
            freq2[ch] = freq2.get(ch, 0) + 1

        for ch in "qwertyuiopasdfghjklzxcvbnm":
            if abs(freq1.get(ch, 0) - freq2.get(ch, 0)) > 3:
                return False
        return True
        