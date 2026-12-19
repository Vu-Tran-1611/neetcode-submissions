class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def partition(l,r): 
            pi = l 

            for i in range(l,r): 
                if nums[i] < nums[r]: 
                    nums[pi],nums[i] = nums[i],nums[pi] 
                    pi += 1 
            
            nums[r],nums[pi] = nums[pi],nums[r]
            return pi

        k = len(nums) - k
        l = 0  
        r = len(nums)-1 

        while l <= r: 
            pivot = partition(l,r) 
            if pivot == k:  
                return nums[pivot] 
            if pivot < k: 
                l = pivot + 1 
            else: 
                r = pivot - 1 
        
                

        
