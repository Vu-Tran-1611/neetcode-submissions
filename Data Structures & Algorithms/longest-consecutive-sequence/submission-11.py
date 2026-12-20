class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        streak = 1 
        hset = set(nums) 

        for v in hset: 
            if v-1 not in hset: 
                longest = 1 

                while v+longest in hset: longest += 1 
                streak = max(streak,longest)
        
        return streak 