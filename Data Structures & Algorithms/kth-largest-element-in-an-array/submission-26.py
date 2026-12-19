import random 
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def quickSelect(l,r): 
            pivot = random.randint(l,r) 
            nums[r],nums[pivot] = nums[pivot],nums[r] 
            p = l 

            for i in range(l,r): 
                if nums[i] < nums[r]: 
                    nums[i],nums[p] = nums[p],nums[i] 
                    p += 1 
            
            nums[p],nums[r] = nums[r],nums[p] 
            return p 
        
        l = 0 
        r = len(nums) - 1 
        k = len(nums) - k 

        while l <= r: 
            pivot = quickSelect(l,r)  
            if pivot == k: return nums[pivot]
            if pivot < k: 
                l = pivot + 1 
            else: 
                r = pivot - 1 
        



        