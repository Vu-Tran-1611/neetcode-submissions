class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float('inf') for _ in range(n+1)] 
        minDist[k] = 0 

        adj = defaultdict(set) 

        for src,nei,wei in times: 
            adj[src].add((nei,wei)) 
        
        minHeap = [(0,k)]  

        while minHeap: 
            dist,node = heapq.heappop(minHeap) 
            if dist > minDist[node]: continue 

            for nei,wei in adj[node]: 
                newDist = dist + wei 
                if newDist < minDist[nei]: 
                    minDist[nei] = newDist 
                    heapq.heappush(minHeap,(newDist,nei))  

        output = max(minDist[1:])
        return output if output != float('inf') else -1 

            