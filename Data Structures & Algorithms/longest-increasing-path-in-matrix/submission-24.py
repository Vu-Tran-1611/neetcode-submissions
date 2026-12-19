class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:   
        rows,cols = len(matrix),len(matrix[0])
        # dp[(r,c)]: Longest increasing path starting ceil(r,c)
        dp = {}
        def dfs(r,c): 
            if (
                r >= rows or 
                c >= cols or 
                r < 0 or 
                c < 0
            ): return 0  

            if (r,c) in dp: 
                return dp[(r,c)]

            dp[(r,c)] = 1 


            if r < rows - 1: 
                if matrix[r][c] < matrix[r+1][c]: 
                    dp[(r,c)] =  max(dp[(r,c)],1 + dfs(r+1,c))
            
            if c < cols - 1: 
                if matrix[r][c] < matrix[r][c+1]: 
                    dp[(r,c)] =  max(dp[(r,c)],1 + dfs(r,c+1)) 
            
              
            if r > 0: 
                if matrix[r][c] < matrix[r-1][c]: 
                    dp[(r,c)] =  max(dp[(r,c)],1 + dfs(r-1,c)) 
            
              
            if c > 0: 
                if matrix[r][c] < matrix[r][c-1]: 
                    dp[(r,c)] =  max(dp[(r,c)],1 + dfs(r,c-1)) 
            
            return dp[(r,c)]
        
        for i in range(rows): 
            for j in range(cols): 
                dfs(i,j)  
        
        print(dp.values())
        return max(dp.values())
                