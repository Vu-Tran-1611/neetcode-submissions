class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        def backtrack(curr,idx): 
            if idx >= len(nums): 
                return 1 if curr == target else 0 
            
            return backtrack(curr-nums[idx],idx + 1) + backtrack(curr+nums[idx], idx + 1)  

        return backtrack(0,0)  

            