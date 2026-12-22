class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        prefixSum = defaultdict(int)
        prefixSum[0] = 1 
        cnt = 0 
        currPS = 0 

        for n in nums: 
            currPS += n 
            prevPS = currPS - k  
            cnt += prefixSum[prevPS]
            prefixSum[currPS] += 1 

        return cnt  
        
        # -1 -1 1 
        #  0  1 2  
        #     i 
        # out = 1 
        #  
        # -1 

        # prefixSum cnt 
        #      0     1 
        #     -1     1
        #     -2     1 
        #      

        # k = 0 

        # 
        