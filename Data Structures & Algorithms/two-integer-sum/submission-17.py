class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = {} 

        for i,v in enumerate(nums): 
            diff = target - v 
            if diff in mp: return [mp[diff],i] 
            mp[v] = i  
        

        # 3 4 5 6 
        # 0 1 2 3 
        #   i 
        # tar = 7
        # diff = 7 - 4 = 3

        # mp = { 3:0 } 
