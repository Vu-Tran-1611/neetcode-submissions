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
        mp = {} 
        while stack: 
            node = stack[-1] 
            if node.left and node.left not in mp: 
                stack.append(node.left)
                
            elif node.right and node.right not in mp: 
                stack.append(node.right) 
            else: 
                node = stack.pop() 
                lh = mp.get(node.left,0) 
                rh = mp.get(node.right,0) 
                if abs(lh-rh) > 1: return False 
                mp[node] = 1 + max(lh,rh) 
        return True 
