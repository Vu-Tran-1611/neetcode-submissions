class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        minDist = [float("inf")] * (n+1) 
        minDist[k] = 0 
        minHeap = [ (0,k) ]
        adj = defaultdict(list) 

        for st,end,weight in times: 
            adj[st].append((weight,end))
        
        while minHeap: 
            currDist,node = heapq.heappop(minHeap) 
            if currDist > minDist[node]: continue 
            
            for weight,nei in adj[node]:  
                nextDist = weight + currDist 
                if nextDist < minDist[nei]: 
                    minDist[nei] = nextDist 
                    heapq.heappush(minHeap,(nextDist,nei))  
        
        out = max(minDist[1:]) 
        return out if out != float("inf") else -1 