import random 
class Solution: 
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def quickSelect(l,r): 
            pivot = random.randint(l,r) 
            nums[r],nums[pivot] = nums[pivot],nums[r] 
            idx = l 

            for i in range(l,r): 
                if nums[i] < nums[r]: 
                    nums[i],nums[idx] = nums[idx],nums[i] 
                    idx += 1 
            
            nums[r],nums[idx] = nums[idx],nums[r] 

            return idx 
        
        k = len(nums) - k 
        l,r = 0,len(nums)-1 

        while l <= r: 
            pivot = quickSelect(l,r) 
            if pivot == k: return nums[pivot] 
            else: 
                if pivot < k: l = pivot + 1 
                else: r = pivot - 1 

        
        