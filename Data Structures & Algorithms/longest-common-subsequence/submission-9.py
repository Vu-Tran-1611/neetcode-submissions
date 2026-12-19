class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # dp[(idx1,idx2)] = the length of longest common subsequence from text1[:idx1] and and text2[:idx2] 

        dp = defaultdict(int)

        def dfs(idx1,idx2): 
            if idx1 >= len(text1): 
                if idx2 < len(text2): 
                    return dp[(idx1-1,idx2)] 
                return dp[(idx1-1,idx2-1)]

            if idx2 >= len(text2):
                if idx1 < len(text1): 
                    return dp[(idx1,idx2-1)] 
                return dp[(idx1-1,idx2-1)] 
            
            if (idx1,idx2) in dp: 
                return dp[(idx1,idx2)] 

            if text1[idx1] == text2[idx2]: 
                dp[(idx1,idx2)] = 1 + dfs(idx1+1,idx2+1) 
            else: 
                dp[(idx1,idx2)] = max(dfs(idx1+1,idx2),dfs(idx1,idx2+1))  
            
            return dp[(idx1,idx2)] 
        
        return dfs(0,0) 





