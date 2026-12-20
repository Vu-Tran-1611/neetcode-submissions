class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        rows = len(matrix) 
        cols = len(matrix[0]) 
        
        histogram = [0] * cols 
        finalArea = 0 
        def getSquare(arr): 
            stack = [] # (v,i) 
            bestArea = 0
            for i,v in enumerate(arr): 
                start = i 
                while stack and stack[-1][0] > v: 
                    sV,sI = stack.pop() 
                    bestArea = max(bestArea, min( i-sI, sV )**2 )
                    start = sI 
                
                stack.append((v,start)) 
            
            while stack: 
                sV,sI = stack.pop() 
                bestArea = max(bestArea, min( len(arr) - sI , sV )**2 )

            return bestArea     

        for i in range(rows): 
            for j in range(cols): 
                if matrix[i][j] == '1': 
                    histogram[j] += 1  
                else: 
                    histogram[j] = 0 
            
            finalArea = max( finalArea,getSquare(histogram) )  

        

        return finalArea 






