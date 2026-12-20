class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sortedNums = sorted(nums) 
        
        head = 0
        tail = len(sortedNums)-1 

        if sortedNums[head] >= target: return  

        else: 
            for i in range(len(sortedNums)): 
                s = sortedNums[head] + sortedNums[tail] 
                if s == target: return [head,tail] 
                elif s > target: tail-=1 
                else: head+=1 
        