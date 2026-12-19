class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        # dp[i][j] = maximum area starting from ceil i,j 
        rows = len(matrix) 
        cols = len(matrix[0])
        dp = [[0] * cols for _ in range(rows) ] 

        for j in range(cols): 
            dp[-1][j] = 1 if matrix[-1][j] == '1' else 0 
        for i in range(rows): 
            dp[i][-1] = 1 if matrix[i][-1] == '1'else 0  
        
        maxArea = 0
        for i in range(rows-2,-1,-1): 
            for j in range(cols-2,-1,-1):  
                if matrix[i][j] == '1':  
                    length = 1 + math.isqrt(min(
                        dp[i+1][j],
                        dp[i][j+1],
                        dp[i+1][j+1] 
                    ))  
                    dp[i][j] = length ** 2  

        for i in range(rows): 
            for j in range(cols): 
                maxArea = max(maxArea, dp[i][j]) 
        return maxArea 
        
        



        