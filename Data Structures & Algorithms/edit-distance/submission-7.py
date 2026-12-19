class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1) 
        n = len(word2) 
        w1 = word1 
        w2 = word2
        # dp[(i,j)] = minimum of operation to make w1[i:] equal w2[j:] 
        dp = {}
        def dfs(i,j): 
            if (i,j) in dp: 
                return dp[(i,j)] 
            if j == n: 
                return m-i 
            if i == m: 
                return n-j 

            if w1[i] != w2[j]: 
                dp[(i,j)] = 1 + min(
                    dfs(i+1,j), 
                    dfs(i,j+1), 
                    dfs(i+1,j+1)
                )    

            else: 
                dp[(i,j)] = dfs(i+1,j+1)  
            return dp[(i,j)] 
        
        return dfs(0,0) 