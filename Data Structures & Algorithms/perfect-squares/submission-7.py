import math 
class Solution:
    def numSquares(self, n: int) -> int:
        queue = deque([n]) 
        visited = set([n])
        res = 0 

        while queue: 
            res += 1 
            for _ in range(len(queue)): 
                node = queue.popleft() 

                for k in range(1,math.isqrt(node) + 1): 
                    nei = node - k**2 
                    if nei == 0: return res  
                    if nei not in visited: 
                        visited.add(nei)
                        queue.append(nei) 
        
        return res 

