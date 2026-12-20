class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int: 
        def largestSquare(heights): 
            stack = [] 
            area = 0 
            
            for i in range(len(heights)): 
                start = i
                while stack and stack[-1][1] > heights[i]: 
                    top_idx,_ = stack.pop()  
                    length = min(i - top_idx,heights[i]) 
                    area = max(area,length ** 2) 
                    start = top_idx 
                
                stack.append((start,heights[i]))
            
            while stack: 
                top_idx,v = stack.pop() 
                length = min(len(heights) - top_idx,v) 
                area = max(area,length ** 2) 
            
            return area 


        cols = len(matrix[0]) 
        rows = len(matrix)
        heights = [0 for _ in range(cols) ]

        maxSquare = 0 
        for i in range(rows): 
            for j in range(cols): 
                heights[j] = heights[j] + 1 if matrix[i][j] == '1' else 0 

            print("times",i, heights)
            maxSquare = max(maxSquare,largestSquare(heights))


       
        return maxSquare