# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxSum = 0  
        
        def dfs(root): 
            if root == None: return 0 

            maxLeft = max(dfs(root.left),0)
            maxRight = max(dfs(root.right),0) 
            self.maxSum = max(self.maxSum,maxLeft + maxRight + root.val)
            
            return root.val + max(maxLeft,maxRight)  
        dfs(root)

        return self.maxSum 