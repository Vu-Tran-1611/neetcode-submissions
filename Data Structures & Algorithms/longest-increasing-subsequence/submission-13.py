class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int: 
        # Bisect left find the first position great than or equal to x 

        def bisect_left(arr,x): 
            l = 0 
            r = len(arr) 
            while l < r: 
                m = (l+r) // 2 
                if arr[m] >= x: r = m  
                else: l = m + 1 
            
            return l 
 

        tail = [] 
        tail_idx = [] 
        tail_parent_i = [-1] * len(nums) 

        for i,v in enumerate(nums): 
            idx = bisect_left(tail,v) 
            if idx == len(tail): 
                tail.append(v) 
                tail_idx.append(i) 
            
            else: 
                tail[idx] = v 
                tail_idx[idx] = i 
            
            if idx != 0: 
                tail_parent_i[i] = tail_idx[idx-1] 
        
        idx = tail_idx[-1] 
        out = [] 

        while idx != -1: 
            out.append(nums[idx]) 
            idx = tail_parent_i[idx] 
        
        return len(out) 
