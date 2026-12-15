class Solution:
    def rob(self, nums: List[int]) -> int:
        #start in either 0 or 1
        dp = [-1] * len(nums)
        def robHelper(index:int) -> int:
            if index >= len(nums):
                return 0
            elif dp[index] != -1:
                return dp[index]
            rob_current = nums[index] + robHelper(index+2)
            skip = robHelper(index+1)
            dp[index] = max(rob_current, skip)
            return dp[index]
        robHelper(0)
        return max(dp)
            