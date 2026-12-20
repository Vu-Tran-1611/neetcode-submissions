class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sortedNums = sorted(nums) 
        flag = sortedNums[0]
        for i in range(1,len(sortedNums)): 
            if flag == sortedNums[i]: return True 
            flag = sortedNums[i]
        return False 
