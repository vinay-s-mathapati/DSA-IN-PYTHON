class Solution:
    def largestInteger(self, num: int) -> int:
        digits = list(str(num))
        even = []
        odd = []
        for digit in digits:
            if int(digit) % 2 == 0:
                even.append(int(digit))
            else:
                odd.append(int(digit))
        even.sort(reverse = True)
        odd.sort(reverse = True)
        res = []
        for digit in digits:
            if int(digit) % 2 == 0:
                res.append(str(even.pop(0)))
            else:
                res.append(str(odd.pop(0)))
        return int("".join(res))
