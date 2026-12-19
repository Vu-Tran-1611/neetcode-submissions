class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        A = []
        for i,v in enumerate(nums):  
            A.append([v,i])

        sortedA = sorted(A) 

        head = 0 
        tail = len(sortedA)-1 
        for i,v in enumerate(sortedA): 
            f = sortedA[head][0]
            e = sortedA[tail][0]
            s =  f+e 
            if s == target: return [
                min(sortedA[head][1],sortedA[tail][1]),
                max(sortedA[head][1],sortedA[tail][1])
            ]
            elif s > target: tail-=1 
            else: head+=1

    