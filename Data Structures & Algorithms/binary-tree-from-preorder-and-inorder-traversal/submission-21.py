# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.mp = {v:i for i,v in enumerate(inorder)} 
        self.idx = 0 
        def build(l,r):  
            if l > r: 
                return None 
            val = preorder[self.idx] 
            self.idx += 1 
            node = TreeNode(val) 
            node.left  = build(l,self.mp[val]-1) 
            node.right = build(self.mp[val]+1,r) 
            return node
            
        root = build(0,len(preorder)-1)
        return root

