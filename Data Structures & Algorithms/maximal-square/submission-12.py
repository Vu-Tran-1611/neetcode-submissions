class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        rows = len(matrix)
        cols = len(matrix[0]) 
        
        # dp[i][j] = The longest length of edge that can form a valid square
        #            starting at cell i,j
        dp = {}

        def dfs(i,j): 
            if (
                i >= rows or 
                j >= cols or 
                matrix[i][j] == '0'
            ):  return 0 

            if (i,j) in dp: 
                return dp[(i,j)] 

            dp[(i,j)] = 1 + min (
                dfs(i+1,j),
                dfs(i,j+1), 
                dfs(i+1,j+1)
            )

            return dp[(i,j)] 
        
        bestArea = 0
        for i in range(rows): 
            for j in range(cols):   
                if matrix[i][j] == '1': 
                    bestArea = max(bestArea, dfs(i,j) ** 2)

        return bestArea 