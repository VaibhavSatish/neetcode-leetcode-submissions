class Solution:
    def climbStairs(self, n: int) -> int:
        #1 or 2 steps at a time
        dp = [-1] * n
        def climbStairsHelper(i: int):
            if i == n:
                return 1
            elif i > n:
                return 0
            elif dp[i] != -1:
                return dp[i]
            dp[i] = climbStairsHelper(1+i) + climbStairsHelper(2+i)
            return dp[i]
        return climbStairsHelper(0)