class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        queue = deque() 
        out = []
        r = 0 
        l = 0 
        while r < len(nums): 
            while queue and nums[r] > nums[queue[-1]]: 
                queue.pop()
                
            queue.append(r) 
            if r+1 >= k: 
                out.append(nums[queue[0]]) 
                l += 1
            if l > queue[0]: 
                queue.popleft() 
            r += 1 

        
        return out 
        # 1 2 1 3  ---- k = 2 
        # 0 1 2 3 
        #  
        #   r  
        # l 
        # q = [1]
        # out = 2 
 
        # anw = 2 , 2 , 3 




        
        