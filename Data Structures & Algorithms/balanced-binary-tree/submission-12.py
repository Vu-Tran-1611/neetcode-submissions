# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool: 
        if not root:return True
        stack = [root] 
        mp = {None:0} 

        while stack: 
            node = stack[-1] 
            if node.left and node.left not in mp: stack.append(node.left) 
            elif node.right and node.right not in mp: stack.append(node.right) 
            else: 
                node = stack.pop() 
                ld = mp[node.left] 
                rd = mp[node.right] 
                if abs(ld-rd) > 1: return False 
                mp[node] = 1 + max(ld,rd) 
            
        return True 
