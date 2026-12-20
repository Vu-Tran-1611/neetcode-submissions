class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0 
        r = len(nums)-1 
        if l == r: return nums[l]
        while l <= r: 
            m = (l+r) // 2
            if nums[m] <= nums[m-1] and nums[m] <= nums[m+1]: 
                return nums[m] 
            elif nums[m] >= nums[m-1] and nums[m] >= nums[m+1]: 
                return nums[m+1] 
            
            if nums[l] < nums[r]: 
                r = m 
            else: 
                l = m 