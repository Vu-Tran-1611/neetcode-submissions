class Solution:
    def countSubstrings(self, s: str) -> int: 
        n = len(s)
        dp = [[False] * n for _ in range(n)]

        for i in range(n): 
            dp[i][i] = True 

        cnt = n

        for strLen in range(2,n+1): 
            for l in range( n - strLen + 1 ): 
                r = strLen + l - 1 
                if s[l] == s[r]: 
                    if strLen == 2: dp[l][r] = True 
                    else: dp[l][r] = dp[l+1][r-1] 

                if dp[l][r]: cnt += 1
        
        return cnt 