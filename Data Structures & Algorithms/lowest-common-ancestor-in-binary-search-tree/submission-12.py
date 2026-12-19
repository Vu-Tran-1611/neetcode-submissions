# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        dump = root 

        while dump: 
            if dump.val > p.val and dump.val > q.val: 
                dump = dump.left 
            elif dump.val < p.val and dump.val < q.val: 
                dump = dump.right 
            else: 
                return dump