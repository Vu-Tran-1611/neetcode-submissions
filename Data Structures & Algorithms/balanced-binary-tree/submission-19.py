# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool: 
        if not root: return True 
        stack = [root] 
        mp = {None:0}
        while stack: 
            root = stack[-1] 
            if root.left and root.left not in mp: 
                stack.append(root.left) 
            elif root.right and root.right not in mp: 
                stack.append(root.right) 
            else: 
                root = stack.pop() 
                lh = mp[root.left] 
                rh = mp[root.right] 
                if abs(lh-rh) > 1: return False  
                mp[root] = 1 + max(lh,rh) 
        
        return True 

