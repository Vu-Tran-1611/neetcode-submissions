class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def bisec_left(arr,x): 
            l = 0 
            r = len(arr)
            while l < r: 
                m = (l+r) // 2 
                if arr[m] >= x:  
                    r = m 
                else: 
                    l = m + 1 
            return l 
        # tail[i]: LIS with length i ending at tail[i] 
        tail = [] 
        tail_idx = [] 
        tail_parent_idx = [-1] * len(nums) 

        for i,n in enumerate(nums): 
            idx = bisec_left(tail,n) 
            
            if idx == len(tail): 
                tail.append(n) 
                tail_idx.append(i) 
            
            else: 
                tail[idx] = n 
                tail_idx[idx] = i 
            
            if idx > 0: 
                tail_parent_idx[i] = tail_idx[idx-1] 
        
        idx = tail_idx[-1] 
        out = []
        while idx != -1: 
            out.append(nums[idx]) 
            idx = tail_parent_idx[idx] 
        
        return len(out) 

