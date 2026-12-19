class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m = len(s1) 
        n = len(s2) 
        p = len(s3)
        if m + n != p: return False 

        #dp[(i,j)] = True if interleave between s1[i:] and s2[j:] 
        #            Equal to s3[k:], for k from 0 to p-1 
        dp = {} 
        
        def dfs(i,j,k): 
            # Base case 
            if (i,j) in dp: return dp[(i,j)] 
            if k == p: 
                return (i == m and j == n)   

            # Recurrence Relation - Transition function 
            res = False 
            if i < len(s1) and s1[i] == s3[k]: 
                res = dfs(i+1,j,k+1) 
            
            if not res and j < len(s2) and s2[j] == s3[k]: 
                res = dfs(i,j+1,k+1) 
            
            dp[(i,j)] = res 

            return dp[(i,j)]
        
        return dfs(0,0,0) 