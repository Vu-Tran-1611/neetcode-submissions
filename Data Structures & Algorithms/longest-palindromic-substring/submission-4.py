class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s) 
        # dp[i][j]: True if s[i:j+1] is palindrome 
        dp = [[False] * n for _ in range(n)] 

        for i in range(n): 
            dp[i][i] = True 

        maxLen = 1 
        idx = 0 
        for strLen in range(2,n+1): 
            for l in range(0,n - strLen + 1 ): 
                r = strLen + l - 1 

                if s[l] == s[r]: 
                    if strLen == 2: 
                        dp[l][r] = True 
                    else: 
                        dp[l][r] = dp[l+1][r-1] 
                if dp[l][r] and strLen > maxLen: 
                    maxLen = strLen 
                    idx = l 
        
        return s[idx : idx+maxLen]