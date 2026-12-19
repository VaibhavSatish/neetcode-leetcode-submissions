from functools import lru_cache
@lru_cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        #cannot rob 0 and -1 together
        #cannot rob adjacent houses
        if len(nums) == 1:
            return nums[0]
        def rob_lin(arr:List[int]):
            size = len(arr)
            dp_table = [-1] * size
            def recurse(i:int):
                if i >= size:
                    return 0
                elif dp_table[i] != -1:
                    return dp_table[i]
                rob_current = arr[i] + recurse(i+2) 
                skip = recurse(i+1)
                dp_table[i] = max(rob_current, skip)
                return dp_table[i]
            return recurse(0)
        return max(rob_lin(nums[:-1]), rob_lin(nums[1:]))
            
            