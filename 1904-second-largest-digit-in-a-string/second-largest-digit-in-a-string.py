class Solution:
    def secondHighest(self, s: str) -> int:
        numbers = [int(char) for char in s if char.isdigit()]
        unique = sorted(set(numbers))
        return int(unique[-2]) if len(unique)>=2 else -1