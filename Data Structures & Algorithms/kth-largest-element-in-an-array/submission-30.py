class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def partition(l,r): 
            pivot = r
            pointer = l 

            for i in range(pivot): 
                if nums[i] < nums[pivot]: 
                    nums[i],nums[pointer] = nums[pointer],nums[i] 
                    pointer += 1 
            
            nums[pivot],nums[pointer] = nums[pointer],nums[pivot] 
            return pointer 
        
        l = 0 
        r = len(nums)-1 
        k = len(nums)-k 

        while l <= r: 
            pivot = partition(l,r) 
            if pivot == k: return nums[pivot] 
            if pivot < k: l = pivot + 1 
            else: 
                r = pivot - 1  
            