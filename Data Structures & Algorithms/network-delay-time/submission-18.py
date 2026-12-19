class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float("inf")] * (n+1) 
        minDist[k] = 0 
        minHeap = [(0,k)] 

        adj = defaultdict(list) 
        for src,tar,wei in times: 
            adj[src].append((wei,tar)) 

        while minHeap: 
            currDist,currNode = heapq.heappop(minHeap) 
            if currDist > minDist[currNode]: continue 

            for wei,nei in adj[currNode]: 
                if wei + currDist < minDist[nei]: 
                    minDist[nei] = wei + currDist 
                    heapq.heappush(minHeap,(minDist[nei],nei)) 
        
        out = max(minDist[1:]) 
        return out if out != float("inf") else -1 