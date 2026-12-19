# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        stack = [root] 
        mp = {None:(0,0)}  # Node: (height,depth)

        while stack: 
            root = stack[-1] 
            if root.left and root.left not in mp: 
                stack.append(root.left) 
            elif root.right and root.right not in mp: 
                stack.append(root.right) 
            else: 
                root = stack.pop() 
                lh,ld = mp[root.left] 
                rh,rd = mp[root.right] 

                mp[root] = (1 + max(lh,rh),max(lh + rh,ld,rd))  
        
        return mp[root][1]
