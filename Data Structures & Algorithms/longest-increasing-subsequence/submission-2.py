class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def bisec_left(arr,x): 
            l = 0 
            r = len(arr) 
            while l < r: 
                m = (l+r) // 2 
                if arr[m] < x: l = m + 1 
                else: r = m
            
            return l 
        
        # tail[i]: there exist a subsequence with length i + 1 ending at tail[i]
        # tail[2,4,5]: 
        # tail[1] = 4 : there exist a subsequence with length 2 ending at 4  
        # nums = [3, 4, 0, 1, 2] 
        #   i  =  0  1  2  3  4 
        #               @ 
        
        # tails = [3, 4]   

        # we should do
        # tails = [0, 4]
        # tails = [0, 1] 
        # tails = [0, 1 ,2 ] 

        # tails = [3, 4] 
        # We should not do 
        # tails = [3,4]

        # return len(tails)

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
                tail_parent_idx[i] = tail_idx[idx - 1] 

        idx = tail_idx[-1] 
        out = []
        while idx != -1: 
            out.append(nums[idx])
            idx = tail_parent_idx[idx] 
        
        return len(out) 

         

