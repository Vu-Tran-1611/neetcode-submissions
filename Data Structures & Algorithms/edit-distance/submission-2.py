class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        m = len(word1) 
        n = len(word2) 
        
        # dp[(i,j)] = minimum number of operations to make 
        #             w1[i:] equal w2[j:] 

        dp = {}
        def dfs(i,j): 
            if (i,j) in dp: return dp[(i,j)]  
            if i >= m and j >= n: return 0  

            if j >= n: 
                # dp[(i,j)] = 1 + dfs(i+1,j)  
                # return dp[(i,j)]
                return m - i 
            if i >= m: 
                # dp[(i,j)] = 1 + dfs(i,j+1) 
                # return dp[(i,j)] 
                return n - j 
            if word1[i] == word2[j]: 
                dp[(i,j)] = dfs(i+1,j+1) 
            else: 
                dp[(i,j)] = min(1 + dfs(i+1,j+1), 1 + dfs(i+1,j), 1 + dfs(i,j + 1)) 
    
            return dp[(i,j)] 

        return dfs(0,0)   
        #       0  1  2  3  4  5  
        #       m  o  n  e  y  _ 
        # 0 m   . 
        # 1 o      .    
        # 2 n         .   
        # 3 k            .   
        # 4 e            .  .
        # 5 y               .  . 
        # 6 s                 
        # 7 _                 
