class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0 
        hset = set(nums) 

        for n in nums: 
            if n-1 not in hset: 
                streak = 1 
                while n + streak in hset: 
                    streak+= 1 
                
                longest = max(longest,streak)  
                
        return longest 