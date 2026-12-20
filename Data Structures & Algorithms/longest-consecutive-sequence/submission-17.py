class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums) 
        longest = 1 

        for n in nums:  
            if n-1 not in nums: 
                streak = 0
                while n + streak in nums: 
                    streak += 1 
                longest = max(longest,streak) 
        
        return longest 
        