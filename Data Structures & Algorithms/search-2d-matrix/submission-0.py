class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        hmap = {}
        count = 0 
        rows = len(matrix) 
        cols = len(matrix[0])
        for r in range(rows): 
            for c in range(cols): 
                hmap[count] = matrix[r][c] 
                count+=1 

        l = 0 
        r = count-1 

        while l <= r: 
            m = (l+r) // 2 
            if hmap[m] == target: 
                return True 
            elif hmap[m] > target: r = m-1 
            else: l = m + 1 
        
        return False 
