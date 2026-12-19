class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0: return False 
        target = sum(nums) // 2 
        dp = set() 
        dp.add(0) 

        for n in nums: 
            copy = dp.copy()
            for s in dp: 
                newSum = n + s 
                if newSum == target: return True 
                if newSum < target: copy.add(newSum) 
            dp = copy 
        
        return False
        