class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float("inf") for _ in range(n+1)] 
        minDist[k] = 0 
        minHeap = [(0,k)] 
        adj = defaultdict(list) 

        for fr,to,wei in times: 
            adj[fr].append((wei,to)) 
        
        while minHeap: 
            dist,curr = heapq.heappop(minHeap) 
            if dist > minDist[curr]: continue 

            for wei,nei in adj[curr]: 
                if wei + dist < minDist[nei]: 
                    minDist[nei] = wei + dist 
                    heapq.heappush(minHeap,(minDist[nei],nei)) 
        
        res = max(minDist[1:]) 
        return res if res != float("inf") else -1