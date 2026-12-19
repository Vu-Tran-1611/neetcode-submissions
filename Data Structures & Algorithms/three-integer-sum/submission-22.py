class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() 
        output = set()
        for i in range(1,len(nums)-1): 
            target = -nums[i] 
            l = 0 
            r = len(nums)-1 

            while l < i and r > i:  
                tmp = nums[l] + nums[r]
                if tmp == target: 
                    output.add( (nums[l],nums[i],nums[r]) ) 
                    l += 1 
                    r -= 1 
                
                elif tmp > target: r -= 1 
                else: l += 1 

        return list(output) 