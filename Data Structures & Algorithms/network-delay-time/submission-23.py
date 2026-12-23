class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minTime = [float('inf')] * (n+1)
        minTime[k] = 0 

        for _ in range(n-1): 
            for s,t,w in times: 
                if minTime[s] != float("inf") and minTime[s] + w < minTime[t]: 
                    minTime[t] = minTime[s] + w 
        
        out = max(minTime[1:])
        return out if out != float("inf") else -1 