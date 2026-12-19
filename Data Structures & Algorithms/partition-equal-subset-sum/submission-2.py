class Solution:
    def canPartition(self, nums: List[int]) -> bool: 
        if sum(nums) % 2 !=0 : return False 

        # dp[i] = sum of t in nums to the previous one in dp 
        # nums = [1, 2, 3, 4] 
        # i       0  1  2  3 

        # dp [0,1,2,3,4,5,6,7] 

        dp = set() 
        dp.add(0) 
        target = sum(nums) // 2 
        for t in nums:  
            copy_dp = dp.copy()
            for i in dp: 
                newSum = t + i 
                if newSum == target: return True  
                if newSum < target: copy_dp.add(t+i) 
            dp = copy_dp

        return target in dp 

        # time complexity: n * target


