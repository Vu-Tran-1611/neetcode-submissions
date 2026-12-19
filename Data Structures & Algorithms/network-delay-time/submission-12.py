class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dist = [float("inf")] * (n+1)  
        dist[k] = 0 
        minHeap = [ (0,k)]
        adj = defaultdict(list) 

        for s,d,w in times: 
            adj[s].append((w,d))

        while minHeap: 
            currDist, currNode = heapq.heappop(minHeap) 
            if currDist > dist[currNode]: continue 

            for w,d in adj[currNode]: 
                newDist = currDist + w 
                if newDist < dist[d]: 
                    dist[d] = newDist 
                    heapq.heappush( minHeap,(newDist,d) ) 
        
        maxDist = max(dist[1:]) 

        return maxDist if maxDist != float("inf") else -1 

