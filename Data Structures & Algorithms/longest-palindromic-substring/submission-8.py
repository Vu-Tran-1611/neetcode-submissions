class Solution:
    def longestPalindrome(self, s: str) -> str:
        # dp[i][j]: longest palindrome in substring s'[:j] with len is i  

        dp = [[False] * (len(s)+1) for i in range(len(s)+1) ]
        maxLen = 1 
        bestLeft = 0 
        for i in range(len(s)+1): 
            dp[i][i] = True  

        for strLen in range(2,len(s)+1): 
            for L in range(len(s) - strLen + 1): 
                R = strLen + L - 1  
                
                if s[L] == s[R]: 
                    if strLen == 2: 
                        dp[L][R] = True 
                    else: 
                        dp[L][R] = dp[L+1][R-1] 
                
                if dp[L][R]: 
                    maxLen = max(maxLen,strLen) 
                    bestLeft = L  
        
        return s[bestLeft:bestLeft+maxLen] 

        # ababd 
        #       a b a b d 
        # 1     T T T T T 
        # 2       
        # 3         
        # 4 
        # 5 

