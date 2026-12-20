class Solution:
   def maxSubArray(self, nums: List[int]) -> int:
        # dp[(i,j)] = sum of the subarray nums[i:j+1]
        dp = {}

        for i in range(len(nums)):
            dp[(i,i)] = nums[i]

        def dfs(i, j):
            if (i,j) in dp:
                return dp[(i,j)]

            dp[(i,j)] = nums[i] + dfs(i+1, j)
            return dp[(i,j)]

        dfs(0, len(nums)-1)

        return max(dp.values())
