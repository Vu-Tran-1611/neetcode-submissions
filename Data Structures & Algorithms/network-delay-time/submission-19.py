class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minDist = [float("inf") for _ in range(n+1)] 
        minDist[k] = 0 
        minHeap = [(0,k)] 

        adj = defaultdict(list) 
        for src,des,wei in times: 
            adj[src].append((wei,des)) 
        
        while minHeap: 
            currDist,currNode = heapq.heappop(minHeap) 
            if currDist > minDist[currNode]: continue 
            for wei,nei in adj[currNode]: 
                if wei + currDist < minDist[nei]: 
                    minDist[nei] = wei + currDist 
                    heapq.heappush(minHeap,(minDist[nei],nei)) 
        
        out = max(minDist[1:])
        return out if out != float("inf") else -1 