# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = root.val  
        def getSum(root): 
            if root is None: return 0 

            left = max(getSum(root.left),0)
            right = max(getSum(root.right),0)
            self.res = max(self.res, root.val + left + right ) 

            return root.val + max(left,right) 
        getSum(root) 
        return self.res
