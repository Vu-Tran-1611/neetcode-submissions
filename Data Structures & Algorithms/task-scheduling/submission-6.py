class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        mp = defaultdict(int)
        for t in tasks: 
            mp[t] += 1 
        
        maxHeap = [] 
        for v in mp.values(): 
            maxHeap.append(-v) 
        
        heapq.heapify(maxHeap) 
        queue = deque() 
        time = 0

        while queue or maxHeap: 
            time += 1 
            if maxHeap: 
                task = -heapq.heappop(maxHeap) 
                task -= 1 
                if task: 
                    queue.append((time + n,task)) 
            
            if queue and queue[0][0] == time : 
                heapq.heappush(maxHeap,-queue.popleft()[1]) 
        
        return time 