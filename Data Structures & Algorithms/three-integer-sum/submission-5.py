class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        hset = set()
        nums.sort() 

        i = 1
        while i <= len(nums) -2:  
            head = 0 
            tail = len(nums) - 1 
            tar = 0 - nums[i] 

            while head < tail and head != i and tail != i: 
                s = nums[head] + nums[tail] 
                if s == tar: 
                    hset.add( tuple((nums[head], nums[i], nums[tail])) ) 
                    head += 1 
                    tail -= 1      
                elif s > tar: tail -= 1 
                else: head += 1 
            i += 1
        return list(hset) 


        #nums: -2 -1  0 1 2 3 
        #inde:  0  1  2 3 4 5 
        #               i    
        # tar = -1 
        # hset => [-1,-1,2] , [-1,0,1]
