# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int: 
        self.bestD = 0  

        def getDiameter(root): 
            if root == None: 
                return 0  
            
            ld = getDiameter(root.left)
            rd = getDiameter(root.right) 
            self.bestD = max(self.bestD,ld + rd) 
            return 1 + max(ld,rd)  
            
        getDiameter(root) 

        return self.bestD 