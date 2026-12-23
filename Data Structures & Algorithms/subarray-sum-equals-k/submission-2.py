class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int: 
        prefixSum = defaultdict(int) # { prefixSum: times } 
        prefixSum[0] = 1 
        currPS = 0 
        cnt = 0 
        for n in nums: 
            currPS += n 
            
            prevPS = currPS - k
            cnt += prefixSum[prevPS]
            
            prefixSum[currPS] += 1 

        return cnt 