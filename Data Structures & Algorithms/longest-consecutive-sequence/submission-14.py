class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hset = set(nums) 
        longest = 0 
        for n in hset: 
            if n-1 not in hset: 
                streak = 1 
                while n+streak in hset: 
                    streak += 1 
                longest = max(longest,streak)
        
        return longest 