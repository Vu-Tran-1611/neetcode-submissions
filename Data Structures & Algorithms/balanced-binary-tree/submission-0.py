# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:  
        flag = True 
        def getHeight(root): 
            nonlocal flag 
            if root == None: return 0 

            lh = 1 + getHeight(root.left) 
            rh = 1 + getHeight(root.right)

            diff =  abs(lh-rh) 
            if diff > 1: flag = False  
            
            return max(lh,rh)

        getHeight(root)
        return flag 
