# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        stack = []
        depths = {} 
        last = None 
        node = root 
        while stack or node:
            if node:
                stack.append(node) 
                node = node.left 
            else:
                node = stack[-1] 
                if not node.right or last == node.right: 
                    stack.pop() 
                    ld = depths.get(node.left,0)
                    rd = depths.get(node.right,0) 
                    if abs(rd-ld) > 1 : return False  
                    depths[node] = 1 + max(ld,rd) 
                    last = node
                    node = None 
                else: node = node.right 
        return True 
