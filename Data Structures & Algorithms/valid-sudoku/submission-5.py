class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(list)
        cols = defaultdict(list)
        hmap = defaultdict(list) 
        
        for r in range(9):
            for c in range(9): 
                if board[r][c] == '.': continue 
                elif board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in hmap[ (r//3,c//3) ]: return False 
                else: 
                    rows[r].append(board[r][c]) 
                    cols[c].append(board[r][c]) 
                    hmap[ (r//3,c//3) ].append(board[r][c]) 

        return True 
 