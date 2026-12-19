class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int: 
        n = len(cost)
        F = [0] * (n+1) 
        F[0] = cost[0] 
        F[1] = cost[1] 

        for i in range(2,n): 
            F[i] = cost[i] +  min(F[i-1],F[i-2]) 
        

        return min(F[n-1],F[n-2])
