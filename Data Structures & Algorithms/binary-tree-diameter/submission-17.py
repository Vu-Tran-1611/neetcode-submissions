# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int: 
        self.res = 0 
        def getDiameter(node): 
            if node is None: 
                return 0 
            
            left = getDiameter(node.left) 
            right = getDiameter(node.right) 
            self.res = max(self.res,left + right) 

            return 1 + max(left,right) 
            
        getDiameter(root)
        return self.res 

# 
#    2
#   / \ 
#  3   4 
#     / \ 
#.   0   1 
#         \ 
#          2 