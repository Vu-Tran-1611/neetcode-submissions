class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost): return -1
        tank = 0  
        start = 0 
        for i in range(len(gas)-1):  

            tank += gas[i] 

            if tank - cost[i] < 0: 
                tank = 0  
                start = i + 1 
            else: 
                tank -= cost[i]  

        return start 
