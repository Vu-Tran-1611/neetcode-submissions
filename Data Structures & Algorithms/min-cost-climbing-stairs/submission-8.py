class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # Min cost to climb to stair case i 
        # 0 1 2 
        # * *   * 
        # *   * *
        #   *   * 
        if len(cost) == 2: 
            return min(cost[0],cost[1])

        dp = [0] * len(cost) 
        dp[0] = cost[0] 
        dp[1] = cost[1] 
        
        for i in range(2,len(cost)): 
            dp[i] = cost[i] + min(dp[i-1],dp[i-2]) 
        
        return min(dp[-1],dp[-2]) 
        

