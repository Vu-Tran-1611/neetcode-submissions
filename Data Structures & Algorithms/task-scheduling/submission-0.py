class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        mp = defaultdict(int) # mp[task] = freq 
        for t in tasks:  
            mp[t] += 1  
        
        heap = [-freq for freq in mp.values()] 

        heapq.heapify(heap) 
        time = 0 
        queue = deque()

        while queue or heap: 
            time += 1 
            if heap: 
                cnt = heapq.heappop(heap) 
                cnt += 1 
                if cnt: 
                    queue.append((cnt,time + n)) 
            if queue and queue[0][1] == time: 
                heapq.heappush(heap,queue.popleft()[0]) 
        
        return time 
