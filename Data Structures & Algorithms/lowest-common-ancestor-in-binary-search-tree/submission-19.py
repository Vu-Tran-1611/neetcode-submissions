# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        lca = root 
        while True and lca: 
            if lca.val > p.val and lca.val > q.val: 
                lca = lca.left 
            elif lca.val < p.val and lca.val < q.val: 
                lca = lca.right 
            else: 
                return lca  
        return lca 


        #    5 
        #  3    8 
        # 1 4  7 9 
        #  2 