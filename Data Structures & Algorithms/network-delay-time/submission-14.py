class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float("inf")] * (n+1) 
        minDist[k] = 0 
        minHeap = [(0,k)] 

        adj = defaultdict(list) 
        for s,d,w in times:
            adj[s].append((w,d)) 
        
        while minHeap: 
            dist,curr = heapq.heappop(minHeap) 
            if dist > minDist[curr]: continue  

            for wei,nei in adj[curr]: 
                newDist = wei + dist 
                if newDist < minDist[nei]: 
                    minDist[nei] = newDist 
                    heapq.heappush(minHeap,(newDist,nei)) 
        
        out = max(minDist[1:]) 
        return out if out != float("inf") else -1
 