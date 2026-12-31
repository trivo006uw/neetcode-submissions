class Solution:
    def climbStairs(self, n: int) -> int:
        # memo = {1:1, 2:2}

        # def climb(x):
        #     if x in memo:
        #         return memo[x]
        #     else:
        #         memo[x] = climb(x - 1) + climb(x - 2)
        #         return memo[x]
        # return climb(n)
        if n <= 2:
            return n
        dp = [0] * (n + 1)
        dp[1], dp[2] = 1,2

        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        return dp[-1]