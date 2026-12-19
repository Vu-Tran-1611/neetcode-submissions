class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        arr = [] 
        for r in range(len(matrix)): 
            for c in range(len(matrix[0])): 
                arr.append(matrix[r][c]) 
        
        l = 0  
        r = len(arr)-1 
        while l <= r: 
            m = (l+r) // 2
            if arr[m] == target: return True 
            if arr[m] < target: l = m+1 
            else: r = m-1

        return False 