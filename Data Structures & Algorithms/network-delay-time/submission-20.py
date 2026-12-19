class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float("inf") for _ in range(n+1)] 
        minDist[k] = 0 

        adj = defaultdict(list)  # src: wei,tar

        for src,tar,wei in times: 
            adj[src].append((wei,tar))  
        
        minHeap = [ (0,k) ] 

        while minHeap: 
            currDist,currNode = heapq.heappop(minHeap) 
            if currDist > minDist[currNode]: continue 
            
            for wei,tar in adj[currNode]: 
                if wei + currDist < minDist[tar]: 
                    minDist[tar] = wei + currDist 
                    heapq.heappush( minHeap,(minDist[tar],tar) ) 
        
        res = max(minDist[1:]) 
        return res if res != float("inf") else -1 
