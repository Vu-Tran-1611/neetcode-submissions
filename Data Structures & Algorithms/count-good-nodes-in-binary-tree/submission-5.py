# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int: 
        stack = [(root,root.val)]
        count = 1 

        while stack:  
            node,maxInPath = stack.pop()  
            if node.right: 
                r = node.right 
                if r.val >= maxInPath:  
                    maxInPath = r.val 
                    count += 1 
                stack.append((r,maxInPath)) 
            
            if node.left: 
                l = node.left  
                if l.val >= maxInPath: 
                    maxInPath = l.val 
                    count += 1 
                stack.append((l,maxInPath)) 
        
        return count 