import random 
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        def quickSelect(l,r): 
            p = random.randint(l,r) 
            nums[p],nums[r] = nums[r],nums[p] 
            pi = l

            for i in range(l,r): 
                if nums[i] < nums[r]: 
                    nums[i],nums[pi] = nums[pi],nums[i] 
                    pi += 1 

            nums[r],nums[pi] = nums[pi],nums[r] 
            return pi
        
        k = len(nums)-k
        l = 0
        r = len(nums)-1 

        while l <= r: 
            pi = quickSelect(l,r) 
            if pi == k: return nums[pi] 
            else: 
                if pi < k: l = pi + 1 
                else: r = pi - 1 


            
    # 2 4 1 5 3 
    # 0 1 2 3 4 
    # l l l   r 
    #   pi    p 
