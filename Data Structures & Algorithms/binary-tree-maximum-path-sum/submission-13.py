# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # dp[node] = maximum path sum starting at node with or without including node in the path
        dp = {None:0} 
        self.res = float('-inf')
        def dfs(node): 
            if not node: return 0 
            if node in dp: return dp[node]   

            maxLeft = max(dfs(node.left),0)
            maxRight = max(dfs(node.right),0) 

            self.res = max(self.res,
                        node.val + maxLeft + maxRight
                        )  

            dp[node] = node.val + max(
                maxLeft, 
                maxRight 
            )
            return dp[node]  
        dfs(root)
        return self.res 