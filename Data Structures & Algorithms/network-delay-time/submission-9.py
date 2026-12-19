class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDistance = [float("inf")] * (n+1) 
        minDistance[k] = 0 
        minHeap = [(0,k)] 
        adj = [[] for i in range(n+1)]  

        for src,des,wei in times: 
            adj[src].append((des,wei)) 
        
        while minHeap: 
            currentDis,node = heapq.heappop(minHeap)  
            if currentDis > minDistance[node]: continue 
            for nei,wei in adj[node]: 
                newDis = currentDis + wei 
                if newDis < minDistance[nei]: 
                    minDistance[nei] = newDis 
                    heapq.heappush(minHeap,(newDis,nei))

        out = max(minDistance[1:])
        return out if out != float("inf") else -1 


        