class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def bisect_left(arr,x): 
            l = 0 
            r = len(arr) 

            while l < r: 
                m = (l + r) // 2 
                if arr[m] < x: 
                    l = m + 1 
                else: 
                    r = m 
            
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
        
        out = [] 
        idx = tail_idx[-1] 

        while idx != -1: 
            out.append(nums[idx]) 
            idx = tail_parent_i[idx] 
        
        return len(out) 


