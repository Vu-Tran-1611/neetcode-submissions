import random 
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
    
        def partition(l,r):
            pivot = random.randint(l,r) 
            nums[pivot],nums[r] = nums[r],nums[pivot] # r = pivot
            pointer = l 

            for i in range(l,r): 
                if nums[i] < nums[r]: 
                    nums[i],nums[pointer] = nums[pointer],nums[i] 
                    pointer += 1 
            
            nums[r],nums[pointer] = nums[pointer],nums[r] # pointer = r =  pivot 

            return pointer
            
        l = 0 
        r = len(nums) - 1 
        k = len(nums) - k 

        while l <= r: 
            pivot = partition(l,r)  
            if pivot == k: return nums[pivot]
            if pivot < k: l = pivot + 1 
            else: r = pivot - 1 