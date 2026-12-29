# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # dp[node] = maximum amount of money robbed starting at subtree where 
        #            node is the root 

        dp = {} 
        def dfs(node,canRob):  
            if node is None: return 0
            if (node,canRob) in dp: return dp[(node,canRob)] 
            
            if canRob: 
                dp[(node,canRob)] = max(
                            # want to rob at this house 
                            node.val + 
                            dfs(node.left,not canRob) + dfs(node.right,not canRob),  
                            # dont want to rob at this house  
                            dfs(node.left,canRob) + dfs(node.right,canRob)
                )  

            else:  
                dp[(node,canRob)] = dfs(node.left,not canRob) + dfs(node.right, not canRob) 
                

            return dp[(node,canRob)]
  
        return dfs(root,True)  