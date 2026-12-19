class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # dp = True if s[:i] can be segmented using wordDict  
        dp = [False for i in range(len(s) + 1)]
        dp[0] = True 

        for i in range(len(s)+1): 
            for w in wordDict: 
                if dp[i]: 
                    if s[i:i + len(w)] == w: 
                        dp[i+len(w)] = True 
        
        return dp[len(s)] 

        