class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m = len(s1)
        n = len(s2) 
        p = len(s3) 
        if m + n != p: return False 

        #dp[(i,j)] = True if interleave between s1[i:] and s2[j:] 
        #            Equal s3[i + j:] 

        dp = {} 
        def dfs(i,j): 
            if (i,j) in dp: return dp[(i,j)] 
            if i + j >= p: 
                return i >= m and j >= n 
            
            res = False 
            if i < m and s1[i] == s3[i+j]: 
                res = dfs(i+1,j) 
            
            if not res and j < n and s2[j] == s3[i+j]: 
                res = dfs(i,j+1) 

            dp[(i,j)] = res 

            return dp[(i,j)] 

        return dfs(0,0) 