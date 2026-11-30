class Solution:
    def maximumNumber(self, num: str, change: list[int]) -> str:
        num = list(num)
        started = False
        for i in range(len(num)):
            new_digit = str(change[int(num[i])])
            if new_digit > num[i]:
                num[i] = new_digit
                started = True
            elif new_digit == num[i] and started:
                continue
            elif started:
                break
        return "".join(num)
