class Solution:
    def numDecodings(self, s: str) -> int:
        # dp[i]: Number of ways to decode the string s has length i 

        dp = [0] * (len(s)+1)
        dp[0] = 1 
        if s[0] != '0': 
            dp[1] = 1 
        else: 
            dp[1] = 0 
        
        for i in range(2,len(s)+1): 
            oneDigit = s[i-1] 
            twoDigit = s[i-2:i] 

            if oneDigit != '0': 
                dp[i] += dp[i-1]   
            
            if 10 <= int(twoDigit) <= 26: 
                dp[i] += dp[i-2] 
        
        return dp[len(s)] 

