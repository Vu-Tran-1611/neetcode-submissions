class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        hmap = {} 
        count = 0 
        rows =  len(matrix) 
        cols = len(matrix[0]) 

        for i in range(rows):
            for j in range(cols): 
                hmap[count] = matrix[i][j] 
                count += 1 

        l = 0 
        r = count-1 

        while l <= r: 
            m = (l+r) // 2  
            if hmap[m] == target: return True 
            if hmap[m] > target: r -= 1 
            else: l += 1 
        
        return False 