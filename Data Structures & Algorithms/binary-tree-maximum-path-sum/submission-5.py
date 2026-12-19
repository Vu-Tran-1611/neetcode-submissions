# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxPathSum = float("-inf")

        def dfs(root): 
            if root == None: 
                return 0 
            
            maxLeft = max(dfs(root.left),0) 
            maxRight = max(dfs(root.right),0) 
            s = root.val + maxLeft + maxRight
            self.maxPathSum = max(self.maxPathSum,s) 

            return root.val + max(maxLeft,maxRight) 
        
        dfs(root) 

        return self.maxPathSum 
            