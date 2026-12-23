class Solution:
    def maxProfit(self, inventory: List[int], orders: int) -> int: 
        maxHeap = [-n for n in inventory]
        heapq.heapify(inventory) 

        total = 0  
        for _ in range(orders):  
            ball = -heapq.heappop(maxHeap) 
            total += ball 
            heapq.heappush(maxHeap,-(ball-1)) 

        return total % (10^9 + 7)

