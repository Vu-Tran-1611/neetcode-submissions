class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float("inf") for i in range(n+1)] 
        minDist[k] = 0 
        minHeap = [(0,k)]
        adj = defaultdict(list) 
        
        for src,tar,wei in times: 
            adj[src].append((wei,tar)) 
        
        while minHeap: 
            dist,curr = heapq.heappop(minHeap) 
            if dist > minDist[curr]: continue 
            for wei,nei in adj[curr]: 
                if dist + wei < minDist[nei]: 
                    minDist[nei] = dist + wei
                    heapq.heappush(minHeap,(minDist[nei],nei)) 
        
        out = max(minDist[1:]) 
        return out if out != float("inf") else -1 
