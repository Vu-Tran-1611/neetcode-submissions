class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost) 
        # dp[i] = Min cost to reach staircase i 
        
        dp = [0] * (n + 1) 
        dp[1] = cost[0] 
        dp[2] = min(cost[0],cost[1]) 

        for i in range(3,n): 
            dp[i] = cost[i] + min(dp[i-1],dp[i-2]) 
        dp[n] = min(dp[n-1],dp[n-2])
        return dp[n]
