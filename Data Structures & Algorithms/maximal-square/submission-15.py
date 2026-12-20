class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        for row in matrix: 
            row.append('0') 
        matrix.append([0] * len(matrix[0]))

        # 1 0 1 0 0 0 
        # 1 0 1 1 1 0 
        # 1 1 1 1 1 0 
        # 1 0 0 1 0 0 
        # 0 0 0 0 0 0 

        rows = len(matrix) # 5 
        cols = len(matrix[0]) # 6 

        # dp[i][j] = Longest edges that can form a valid square 
        #            starting at cell i,j 
        dp = [ [0] * (cols) for _ in range(rows)] 

        bestArea = 0 
        for i in range(rows-2,-1,-1): 
            for j in range(cols-2,-1,-1):  
                if matrix[i][j] != '0': 
                    dp[i][j] = 1 + min(
                        dp[i+1][j], 
                        dp[i][j+1], 
                        dp[i+1][j+1] 
                    ) 
                    bestArea = max(bestArea,dp[i][j] ** 2) 
        
        return bestArea 
