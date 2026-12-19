class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0: return False  

        target = sum(nums) // 2 
        dp = set([0]) 
        
        for n in nums: 
            copy_dp = dp.copy() 
            for s in dp: 
                newS = n + s 
                if newS == target: return True 
                if newS > target: continue 
                copy_dp.add(newS) 
            dp = copy_dp 

        return False 