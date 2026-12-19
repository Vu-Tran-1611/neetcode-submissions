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

        def build(l,r):  
            if l > r: return None 
            val = preorder[self.idx]
            self.idx += 1 
            
            root = TreeNode(val) 
            root.left = build(l,mp[val]-1) 
            root.right = build(mp[val]+1,r) 
            
            return root 
        
        root = build(0,len(preorder)-1) 
        return root 

