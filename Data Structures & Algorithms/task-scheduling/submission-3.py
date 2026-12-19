class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int: 
        mp = defaultdict(int) 
        for t in tasks:
            mp[t] += 1 
        
        maxHeap = [-v for v in mp.values()] 
        heapq.heapify(maxHeap) 

        queue = deque() 
        time = 0 
        while maxHeap or queue: 
            time += 1 
            if maxHeap: 
                task = heapq.heappop(maxHeap) 
                task += 1 
                if task: 
                    queue.append((task,time + n)) 
            if queue and queue[0][1] == time: 
                heapq.heappush(maxHeap,queue.popleft()[0]) 
        
        return time 