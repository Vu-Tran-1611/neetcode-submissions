class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() 
        output = set()
        for i in range(1,len(nums)-1): 
            target = -nums[i] 
            l = 0 
            r = len(nums)-1 

            while l < i and r > i: 
                if nums[l] + nums[r] == target: 
                    output.add([l,i,r]) 
                    l += 1 
                    r -= 1 
        
        return list(output) 