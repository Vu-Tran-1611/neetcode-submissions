class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        mp = {} 

        def dfs(total,i):  

            if total == amount: 
                return 1 
            
            if total > amount: 
                return 0
            
            if i >= len(coins): return 0 

            if (total,i) in mp: 
                return mp[(total,i)] 

            mp[(total,i)] = dfs(total + coins[i],i) + dfs(total,i+1) 
            
            return mp[(total,i)] 

        return dfs(0,0)
