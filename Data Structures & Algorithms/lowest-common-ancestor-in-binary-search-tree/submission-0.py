# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if root == None or root.val ==  p.val or root.val == q.val: 
            return root  
        lAncestor = self.lowestCommonAncestor(root.left,p,q) 
        rAncestor = self.lowestCommonAncestor(root.right,p,q)  

        if lAncestor and rAncestor: return root 
        return lAncestor if lAncestor else rAncestor 
            
            
