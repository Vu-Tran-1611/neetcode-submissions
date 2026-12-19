# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = root.val
        def getMax(root):  
            if root == None: return 0 
            
            left = max(getMax(root.left),0)
            right = max(getMax(root.right),0) 
            self.res = max(self.res,left + right + root.val) 

            return root.val + max(left,right) 
        
        getMax(root) 

        return self.res 

