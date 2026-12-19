# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        mp = {v:i for i,v in enumerate(inorder)} 
        self.idx = 0 
        def buildTree(l,r):  
            if l > r: return None 
            v = preorder[self.idx]
            root = TreeNode(v) 
            self.idx += 1 

            root.left = buildTree(l,mp[v]-1)
            root.right = buildTree(mp[v]+1,r) 

            return root 

        return buildTree(0,len(preorder)-1) 

     
