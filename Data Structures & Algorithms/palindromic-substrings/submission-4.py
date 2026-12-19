class Solution:
    def countSubstrings(self, s: str) -> int:
        #dp[i][j]: True if s[i:j+1] is Palindrome 

        dp = [[False] * (len(s)+1) for _ in range(len(s)+1)] 
        cnt = len(s)
        for i in range(len(s)): 
            dp[i][i] = True     
  
        
        for strLen in range(2,len(s)+1): 
            for L in range(len(s)-strLen+1): 
                R = strLen+L-1 
                if s[L] == s[R]: 
                    if strLen == 2: 
                        dp[L][R] = True 
                    else: 
                        dp[L][R] = dp[L+1][R-1] 

                if dp[L][R]: cnt += 1
        
        return cnt 