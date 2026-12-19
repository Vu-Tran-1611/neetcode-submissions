class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0 
        streak = defaultdict(int)

        for n in nums: 
            if streak[n] == 0: 
                streak[n] = streak[n-1] + streak[n+1] + 1 
                streak[n - streak[n-1] ] = streak[n] 
                streak[n + streak[n+1] ] = streak[n] 
                res = max(res,streak[n]) 
        
        return res