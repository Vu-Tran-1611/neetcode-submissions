class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sortedNums = sorted(nums) 
        for i in range(1,len(sortedNums)): 
            if sortedNums[i] == sortedNums[i-1]: return True 
        return False
