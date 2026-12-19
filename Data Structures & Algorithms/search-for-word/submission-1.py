class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool: 
        rows = len(board) 
        cols = len(board[0])
        def dfs(r,c,idx): 
            if idx == len(word): 
                return True 
            if (
                r >= rows or 
                c >= cols or 
                r < 0 or 
                c < 0 or 
                board[r][c] == "#" or 
                board[r][c] != word[idx]
            ): return False 

            tmp = board[r][c]
            board[r][c] = "#" 
            find = (
                dfs(r+1,c,idx+1) or 
                dfs(r-1,c,idx+1) or 
                dfs(r,c-1,idx+1) or 
                dfs(r,c+1,idx+1) 
            )
            board[r][c] = tmp 

            return find 
        
        for i in range(rows): 
            for j in range(cols): 
                if board[i][j] == word[0]: 
                    if dfs(i,j,0): 
                        return True 
        
        return False 