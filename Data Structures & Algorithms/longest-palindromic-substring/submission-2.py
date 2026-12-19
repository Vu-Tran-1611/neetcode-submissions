class Solution:
    def longestPalindrome(self, s: str) -> str: 
        n = len(s)
        dp = [[False] * n for _ in range(n)] 

        resIdx = 0
        resLen = 0 
        
        for lenStr in range(1,n+1): 
            for l in range(0, n - lenStr + 1): 
                r = l + lenStr - 1 

                if s[l] == s[r]: 
                    if lenStr <=2 : 
                        dp[l][r] = True 
                    
                    else: 
                        dp[l][r] = dp[l+1][r-1] 
                if dp[l][r] and lenStr > resLen: 
                    resIdx = l 
                    resLen = lenStr 
        
        return s[resIdx:resIdx + resLen] 
