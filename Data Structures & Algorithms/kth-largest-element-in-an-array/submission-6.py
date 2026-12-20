import random
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int: 
        def partition(l,r): 
            pivot = random.randint(l,r) 
            nums[r], nums[pivot] = nums[pivot], nums[r]  
            pivot = nums[r] 

            pointer = l 
            
            for i in range(l,r): 
                if nums[i] < pivot: 
                    nums[pointer], nums[i] = nums[i], nums[pointer]
                    pointer += 1 

            nums[pointer],pivot = pivot,nums[pointer] 
            pivot = pointer
            return pivot

        l = 0 
        r = len(nums) - 1 
        k = len(nums) - k
        while l <= r: 
            pivot = partition(l,r) 
            if pivot == k: return nums[pivot] 
            elif pivot < k: l = pivot + 1
            else: r = pivot - 1 

