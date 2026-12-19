# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int: 
        self.maxPath = float("-inf")
        def getPath(root): 
            if root == None: 
                return 0  
            
            maxLeft = max(getPath(root.left),0)
            maxRight = max(getPath(root.right),0) 
            
            self.maxPath = max(self.maxPath,( 
                root.val + maxLeft + maxRight 
            ))

            return root.val + max(maxLeft,maxRight) 
        getPath(root) 
        return self.maxPath 

