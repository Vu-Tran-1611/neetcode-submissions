class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        hset = set(nums) 
        streak = 0 

        for i in hset: 
            if (i-1) not in hset: 
                longest = 1 
                while (i + longest) in hset: 
                    longest+=1  
                
                streak = max(streak,longest)
        
        return longest 