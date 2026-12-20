import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def partition(l,r): 
            pivot = random.randint(l,r)  
            pivotValue = nums[pivot]
            nums[r], pivotValue = pivotValue, nums[r] 
            pointer = l 

            for i in range(l,r): 
                if nums[i] < pivotValue: 
                    nums[l], nums[pointer] = nums[pointer], nums[l] 
                    pointer += 1 
            
            
            pivotValue, nums[pointer] = nums[pointer], pivotValue 

            return pointer 
        
        l = 0 
        r = len(nums) - 1  
        k = len(nums) -k
        while l <= r: 
            pivot = partition(l,r) 
            if pivot == k: return nums[pivot] 
            if pivot > k: l = pivot + 1 
            else: r = pivot - 1 
        