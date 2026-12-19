class Solution:
    def longestConsecutive(self, nums: List[int]) -> int: 
        nums = set(nums) 
        longest = 0 
        for n in nums:  
            if n-1 not in nums: 
                streak = 1
                while n + streak in nums: 
                    streak += 1 
                longest = max(longest,streak) 
        
        return longest 
        