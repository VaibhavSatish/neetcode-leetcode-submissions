class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        #last index = len(cost)
        dp = [-1]*(len(cost)+1)
        def minCostClimbingStairsHelper(index:int):
            if index >= len(cost):
                return 0
            elif dp[index] != -1:
                return dp[index]
            dp[index] = cost[index]+min(minCostClimbingStairsHelper(index+1), minCostClimbingStairsHelper(index+2))
            return dp[index]
        zero = minCostClimbingStairsHelper(0)
        one = minCostClimbingStairsHelper(1)
        return min(zero, one)

