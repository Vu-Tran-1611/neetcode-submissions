class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        w1 = word1 
        w2 = word2
        m = len(w1) 
        n = len(w2) 

        # dp[(i,j)] = minimum operation to make w1[i:] equal w2[j:] 
        dp = {}

        def dfs(i,j): 
            if i == m and j == n: 
                return 0 
            if (i,j) in dp: return dp[(i,j)] 
            if i == m: 
                return n - j 
            if j == n: 
                return m - i
            
            if w1[i] != w2[j]: 
                dp[(i,j)] = min( 
                    1 + dfs(i+1,j), 
                    1 + dfs(i,j+1), 
                    1 + dfs(i+1,j+1)
                )
            else: 
                dp[(i,j)] = dfs(i+1,j+1) 

            return dp[(i,j)] 
        
        return dfs(0,0)
            