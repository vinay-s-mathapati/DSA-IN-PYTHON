class Solution:
    def countLargestGroup(self, n: int) -> int:
        freq = {}
        for i in range(1, n+1):
            num = i
            digit_sum = 0

            while num>0:
                digit = num % 10
                digit_sum += digit
                num //= 10

            freq[digit_sum] = freq.get(digit_sum, 0) + 1
        max_freq = max(freq.values())

        count = 0
        for value in freq.values():
            if value ==  max_freq:
                count += 1
        return count
