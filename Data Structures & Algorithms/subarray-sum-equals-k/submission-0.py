class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        prefixSum = defaultdict(int)
        prefixSum[0] = 1 
        cnt = 0 
        currPS = 0 

        for n in nums: 
            currPS += n 
            prefixSum[currPS] += 1 
            prevPS = currPS - k  
            cnt += prefixSum[prevPS]

        return cnt  
        
        # 2 -1 1 2 
        # 0  1 2 3 
        #        i 
        # out = 4  
        #  
        # 4 - k = 4 - 2 = 2 

        # prefixSum cnt 
        #      0     1 
        #      2     2  
        #      1     1 
        #      4     1    

        # k = 2 

        # 
        