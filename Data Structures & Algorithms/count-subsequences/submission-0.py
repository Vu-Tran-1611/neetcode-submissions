class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        m = len(s) 
        n = len(t) 

        if m < n: return 0 

        # dp[(i,j)] = number of distinct subsequence of s[i:] equal t[j:]   
        dp = {} 

        def dfs(i,j):   
            
            if j >= n:  
                return 1  
            if i >= m: 
                return 0 

            if (i,j) in dp:
                return dp[(i,j)] 
            
            dp[(i,j)] = 0 
            if s[i] == t[j]: 
                dp[(i,j)] += dfs(i+1,j+1) + dfs(i+1,j) 
            else: 
                dp[(i,j)] += dfs(i+1,j) 

            return dp[(i,j)] 
        
        return dfs(0,0) 


        #       0   1   2   3  
        #       c   a   t   _ 
        # 0 c   .           1 
        # 1 a       .       1 
        # 2 a           .   1
        # 3 a           1   1
        # 4 t           1   1
        # 5 _   0   0   0   1 