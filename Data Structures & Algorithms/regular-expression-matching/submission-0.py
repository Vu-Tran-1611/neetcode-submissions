class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(s) 
        n = len(p) 

        #dp[(i,j)] = True if s[i:] equal p[j:]
        dp = {} 

        def dfs(i,j): 
            
            if i == m and j == n: 
                return True 

            if i >= m or j >= n:  
                if p[j] == '*': return True 
                if m - i == 1 and p[j] == '.': return True
                return False 

            if (i,j) in dp: 
                return dp[(i,j)] 

            if s[i] == p[j]: 
                dp[(i,j)] = dfs(i+1,j+1)
            
            else: 
                if p[j] == '.': 
                    dp[(i,j)] = dfs(i+1,j+1) 
                elif p[j] == '*': 
                    dp[(i,j)] = (
                        dfs(i+1,j) or 
                        dfs(i+1,j+1)
                    )
                else: 
                    dp[(i,j)] = False  

            return dp[(i,j)] 

        return dfs(0,0)


        #       0  1  2 
        #       a  *  _ 
        # 0 a         F
        # 1 a         F 
        # 2 _   F  T  T 