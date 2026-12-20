class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hmap = {} 
        for i,v in enumerate(nums):  
            if v not in hmap: hmap[v] = i 

        sortedNums = sorted(nums) 

        head = 0 
        tail = len(sortedNums)-1 
        for i,v in enumerate(sortedNums): 
            f = sortedNums[head] 
            e = sortedNums[tail] 
            s =  f+e 
            if s == target: return [hmap[f],hmap[e]] 
            elif s > target: tail-=1 
            else: head+=1

    