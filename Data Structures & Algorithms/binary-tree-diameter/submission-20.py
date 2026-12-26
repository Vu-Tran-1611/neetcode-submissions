# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int: 
        if not root: return 0 
        mp = {None: (0,0)}  # node: height,diameter
        stack = [root] 
        while stack:    
            node = stack[-1] 
            if node.left and  node.left not in mp: stack.append(node.left) 
            elif node.right and  node.right not in mp: stack.append(node.right) 
            else:  
                node = stack.pop()
                lh,ld = mp[node.left]  
                rh,rd = mp[node.right]  
                height = 1 + max(lh,rh) 
                diameter = max(ld,rd,lh + rh)
                mp[node] = (height,diameter) 
                
        return mp[root][1]

