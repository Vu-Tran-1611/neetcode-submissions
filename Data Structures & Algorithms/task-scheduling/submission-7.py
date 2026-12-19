class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = defaultdict(int) 
        for t in tasks: 
            freq[t] += 1 

        time = 0 
        maxHeap = [-v for v in freq.values()] 
        heapq.heapify(maxHeap) 
        queue = deque() 

        while maxHeap or queue:  
            time += 1 
            if maxHeap: 
                task = -heapq.heappop(maxHeap) 
                task -= 1 
                if task: 
                    queue.append((task,time + n)) 
            
            if queue and queue[0][1] == time: 
                task = -queue.popleft()[0] 
                heapq.heappush(maxHeap,task) 
        
        return time 
                
