class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dist = [float("inf")] * (n+1)
        # dist[k] = 0 
        minHeap = [(0,k)]

        graph = defaultdict(list) 
        for s,d,w in times: 
            graph[s].append((d,w)) 

        while minHeap: 
            w1,n = heapq.heappop(minHeap) 
            if w1 > dist[n]: continue 

            for n2,w2 in graph[n]: 
                newDist = w1 + w2 
                if newDist < dist[n2]: 
                    heapq.heappush(minHeap,(newDist,n2)) 
                    dist[n2] = newDist 
        
        out = max(dist[1:]) 
        return out if out != float('inf') else -1 
    