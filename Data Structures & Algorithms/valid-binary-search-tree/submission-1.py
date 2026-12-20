# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:  
        if not root or (not root.left and not root.right): 
            return True 

        if not root.left and root.right: 
            return root.val < root.right.val 
        if not root.right and root.left: 
            return root.val > root.left.val

        if root.val > root.left.val and root.val < root.right.val: 
            return self.isValidBST(root.left) and self.isValidBST(root.right)
        
        else: return False
    
