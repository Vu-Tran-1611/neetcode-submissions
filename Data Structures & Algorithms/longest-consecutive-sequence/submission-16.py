class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0  
        mp = set(nums)
        for n in mp: 
            if n-1 not in mp: 
                streak = 1  
                while n + streak in mp: 
                    streak += 1 
                
                longest = max(longest,streak) 
        
        return longest 