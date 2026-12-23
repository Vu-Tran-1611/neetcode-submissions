class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        minCost = [float('inf')] * n 
        minCost[src] = 0 

        for _ in range(k+1): 
            tmp = minCost.copy()
            for s,t,w in flights: 
                if minCost[s] != float('inf') and minCost[s] + w < tmp[t]: 
                    tmp[t] = minCost[s] + w 

            minCost = tmp 
        
        return minCost[dst] if minCost[dst] != float('inf') else -1 