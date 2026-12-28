# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.mp = { v:i for i,v in enumerate(inorder) }
        self.idx = 0 

        def build(l,r): 
            if l > r or self.idx >= len(preorder): return None   
            val = preorder[self.idx] 
            self.idx += 1 
            root = TreeNode(val) 
            root.left = build(l,self.mp[val]-1) 
            root.right = build(self.mp[val]+1,r)
            return root  
        
        return build(0,len(preorder)-1)