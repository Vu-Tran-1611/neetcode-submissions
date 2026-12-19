class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float("inf")] * (n+1) 
        minDist[k] = 0 
        
        adj = defaultdict(list) 

        for src,dest,wei in times: 
            adj[src].append((wei,dest)) 
        
        minHeap = [(0,k)] 

        while minHeap: 
            currDist,currSrc = heapq.heappop(minHeap) 
            if currDist > minDist[currSrc]: continue 

            for wei,dest in adj[currSrc]: 
                newDist = wei + currDist  
                if newDist < minDist[dest]: 
                    minDist[dest] = newDist 
                    heapq.heappush(minHeap,(newDist,dest))  
        
        out = max(minDist[1:]) 
        return out if out != float("inf") else -1 


