class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        minDist = [float("inf")] * n
        minDist[src] = 0  

        for _ in range(k + 1):  
            tmp = minDist.copy()
            for s,d,w in flights: 
                if minDist[s] != float("inf") and minDist[s] + w < minDist[d]: 
                    tmp[d] = minDist[s] + w  
            minDist = tmp
        

        return minDist[dst] if minDist[dst] != float("inf") else -1