class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        dest = [float("inf")] * (n+1) 
        dest[k] = 0 
        minHeap = [(0,k)] 
        adj = defaultdict(list)

        for src,des,w in times: 
            adj[src].append((des,w))  

        while minHeap: 
            dis,node = heapq.heappop(minHeap) 
            if dis > dest[node]: continue  
            for nei,wei in adj[node]: 
                newDis = dis + wei 
                if newDis < dest[nei]: 
                    dest[nei] = newDis 
                    heapq.heappush(minHeap,(newDis,nei)) 
        
        out = max(dest[1:]) 

        return out if out != float("inf") else -1 