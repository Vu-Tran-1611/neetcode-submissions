# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        self.res = 0 
        def getDepth(root): 
            if root == None: 
                return 0 
            leftDepth = 1 + getDepth(root.left) 
            rightDepth = 1 + getDepth(root.right)           
            self.res = max(self.res,leftDepth,rightDepth)    
            
            return max(leftDepth,rightDepth)

        getDepth(root) 
        return self.res 