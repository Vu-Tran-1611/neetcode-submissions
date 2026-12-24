class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(p) 
        n = len(s) 

        # dp[(i,j)] = True if s[:i] equal p[:j] 
        dp = {}
        def dfs(i,j): 
            if (i,j) in dp: 
                return dp[(i,j)]  
            if j >= n: 
                return (i >= m) or (i == m-1 and p[i] == "*") 
            if i >= m:
                return j >= n    

            if p[i] == s[j] or p[i] == '?': 
                dp[(i,j)] = dfs(i+1,j+1)   
            
            else: 
                if p[i] == '*':  
                    dp[(i,j)] = dfs(i,j+1) or dfs(i+1,j+1)
                else: 
                    dp[(i,j)] = False 
            return dp[(i,j)] 
        
        return dfs(0,0)

        #       0  1  2  4  5 
        #       a  b  c  d  _ 
        # 0 a   o 
        # 1 .      o  o   
        # 2 *         o  o 
        # 3 _            

        # s = a b c d 
        # p = a . *  

        #       0 1 2 3 
        #       a a b _ 
        # 0 c   o o   
        # 1 *     o 
        # 2 a 
        # 3 * 
        # 4 b 
        # 5 _        

       
