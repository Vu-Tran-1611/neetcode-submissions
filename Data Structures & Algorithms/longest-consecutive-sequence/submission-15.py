class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mp = set(nums) 
        longest = 0 

        for n in mp: 
            if n-1 not in mp: 
                streak = 1 
                while n+streak in mp: 
                    streak+=1 
                longest = max(streak,longest)
        
        return longest 