class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dist = [float("inf")] * (n+1) 
        dist[k] = 0
        minHeap = [(0,k)] 
        adj = defaultdict(list) 
        for src,dest,wei in times: 
            adj[src].append((dest,wei)) 
        
        while minHeap: 
            currDist, node = heapq.heappop(minHeap) 
            if currDist > dist[node]: continue 

            for dest,wei in adj[node]: 
                newDist = currDist + wei
                if newDist < dist[dest]: 
                  dist[dest] = newDist 
                  heapq.heappush(minHeap,(newDist,dest)) 
        
        out = max(dist[1:] ) 
        return out if out != float("inf") else -1 

