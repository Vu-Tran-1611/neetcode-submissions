import random 
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def quickSelect(l,r): 
            pivot = random.randint(l,r) 
            nums[pivot],nums[r] = nums[r],nums[pivot] 
            pi = l

            for i in range(l,r): 
                if nums[i] < nums[r]: 
                    nums[i],nums[pi] = nums[pi],nums[i] 
                    pi += 1 
            
            nums[pi],nums[r] = nums[r],nums[pi] 
            return pi 
        
        l = 0 
        r = len(nums) - 1 
        k = len(nums) - k 

        while l <= r: 
            pi = quickSelect(l,r) 
            if pi == k: return nums[pi] 
            else: 
                if pi < k: l = pi + 1 
                else: r = pi - 1 
        

            