class Solution:
    def maxArea(self, heights: List[int]) -> int:
        head = 0 
        tail = len(heights) - 1 
        out = 0  

        while head in range(len(heights)) and head < tail: 
            if heights[head] >= heights[tail]:
                out = max( heights[tail] * (tail-head) , out )  
                tail-=1 
            else: 
                out = max( heights[head] * (tail-head) , out )  
                head += 1  


        return out 
#   1 7 2 5 4 7 3 6 
#   0 1 2 3 4 5 6 7 
#     h         t   
# out = 0 


# 4 2 3 7 
# 0 1 2 3 
