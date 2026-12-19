class Solution:
    def jump(self, nums: List[int]) -> int:
        l = r = 0 
        cnt = 0 

        while r < len(nums)-1: 
            cnt += 1  
            maxJump = nums[l]
            for i in range(l,r+1): 
                maxJump = max(maxJump,nums[i] + i) 
            
            l = r + 1 
            r = maxJump 

        return cnt  

        # 4  3 4 2 3 4 5 1 
        # 0  1 2 3 4 5 6 7 
        # l. l       l 
        # r              r 

        # maxJump = 7 
        # 