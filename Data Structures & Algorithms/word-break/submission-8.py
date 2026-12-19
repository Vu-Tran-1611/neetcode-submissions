class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        #dp[i] = true if s[:i+1] or s with length i can be segmented using wordDict 
        dp = [False] * (len(s)+1) 
        
        dp[0] = True 

        for i in range(len(s)+1): 
            if dp[i]: 
                for w in wordDict: 
                    if s[i: i + len(w)] ==  w: 
                        dp[i+len(w)] = True  
        
        return dp[len(s)] 
 