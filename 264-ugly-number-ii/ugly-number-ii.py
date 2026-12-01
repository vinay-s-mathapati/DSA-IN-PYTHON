class Solution:
    def nthUglyNumber(self, n: int) -> int:
        dp = [0]*n
        dp[0] = 1
        i2 = i3 = i5 = 0
        for i in range(1, n):
            a = dp[i2]*2
            b = dp[i3]*3
            c = dp[i5]*5

            mini = min(a, b, c)
            dp[i] = mini

            if mini == a:
                i2 += 1
            if mini == b:
                i3 += 1
            if mini == c:
                i5 += 1
        return dp[n-1]
