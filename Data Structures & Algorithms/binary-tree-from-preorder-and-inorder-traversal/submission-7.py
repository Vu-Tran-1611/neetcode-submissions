# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        hmap = {v:i for i,v in enumerate(inorder)} 
        self.preIdx = 0 

        def dfs(l,r): 
            if l > r: return None 
            rootVal = preorder[self.preIdx] 
            self.preIdx += 1 

            m = hmap[rootVal] 
            node = TreeNode(val=rootVal) 
            
            node.left = dfs(l,m-1) 
            node.right = dfs(m+1,r) 

            return node 
        return dfs(0,len(preorder)-1)