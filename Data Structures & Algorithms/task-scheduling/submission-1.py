class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        mp = defaultdict(int)
        for t in tasks: 
            mp[t] += 1 
        maxHeap = [-freq for freq in mp.values()] 
        heapq.heapify(maxHeap) 
        time = 0 
        queue = deque() 

        while queue or maxHeap: 
            time += 1 
            if maxHeap: 
                cnt = heapq.heappop(maxHeap) 
                cnt += 1 
                if cnt: queue.append((cnt,time+n)) 
            
            if queue and queue[0][1] == time: 
                heapq.heappush(maxHeap,queue.popleft()[0]) 

        return time 
