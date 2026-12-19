class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int: 
        n = len(cost)
        total = 0
        i = 2 
        while i <= n-1 :
            cost[i] += min(cost[i-1],cost[i-2]) 
            i += 1 
        return min(cost[n-1],cost[n-2])


