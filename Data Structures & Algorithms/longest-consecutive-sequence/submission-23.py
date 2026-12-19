class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums) 
        longest = 0
        for n in nums: 
            if n - 1 not in nums: 
                k = 0 
                while n + k in nums: 
                    k += 1  
                longest = max(longest,k)
        
        return longest 
