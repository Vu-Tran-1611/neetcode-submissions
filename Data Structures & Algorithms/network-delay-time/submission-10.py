class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float("inf")] * (n+1) 
        minDist[k] = 0 
        adjList = defaultdict(list)

        for u,v,t in times: 
            adjList[u].append((t,v))

        minHeap = [(k,0)] 

        while minHeap: 
            node,currDis = heapq.heappop(minHeap)

            if currDis > minDist[node]: continue 

            for w,nei in adjList[node]: 
                newDist = w + currDis 
                if newDist < minDist[nei]: 
                    minDist[nei] = newDist 
                    heapq.heappush(minHeap,(nei,newDist)) 
                     
        out = max(minDist[1:]) 
        return out if out != float("inf") else -1 
        