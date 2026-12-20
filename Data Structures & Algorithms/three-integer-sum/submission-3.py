class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        hset = set()
        nums.sort() 

        if len(nums) == 3 and nums[1] == nums[0]+nums[2]: 
            return tuple((nums[0],nums[1],nums[2]))

        for i in range(1,len(nums) -2): 
            head = 0 
            tail = len(nums) - 1 
            tar = 0 - nums[i] 

            while head < tail and head != i and tail != i: 
                s = nums[head] + nums[tail] 
                if s == tar: 
                    hset.add( tuple((nums[head], nums[i], nums[tail])) )
                    break             
                elif s > tar: tail -= 1 
                else: head += 1 
        
        return list(hset) 


        #nums: -4 -1 -1 0 1 2
        #inde:  0  1  2 3 4 5 
        #                   i
        # tar = -1 
        # hset => [-1,-1,2] , [-1,0,1]
