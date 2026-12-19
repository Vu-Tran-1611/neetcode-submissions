# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.mp = {v:i for i,v in enumerate(inorder)}  
        self.index = 0
        def build(l,r): 
            if l > r: return None 
            root = TreeNode( val = preorder[self.index] )  
            self.index += 1  
            root.left = build(l,self.mp[root.val]-1)  
            root.right = build(self.mp[root.val]+1,r)
            return root 
        
        root = build(0,len(preorder)-1) 
        return root



