class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float("inf")] * (n+1) 
        minDist[k] = 0 

        minHeap = [(0,k)] 
        adjList = defaultdict(list) 

        for u,v,t in times: 
            adjList[u].append((t,v)) 
        
        while minHeap: 
            currDist,node = heapq.heappop(minHeap) 
            if currDist > minDist[node]: continue 

            for w,nei in adjList[node]: 
                newDist = currDist + w 
                if newDist < minDist[nei]: 
                    minDist[nei] = newDist 
                    heapq.heappush(minHeap,(newDist,nei)) 
        
        out = max(minDist[1:]) 
        return out if out != float("inf") else -1 
