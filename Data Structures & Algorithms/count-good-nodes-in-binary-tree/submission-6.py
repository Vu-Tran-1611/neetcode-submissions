# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int: 
        queue = deque([(root,root.val)])
        count = 1 

        while queue:  
            node,maxInPath = queue.popleft() 
            if node.left: 
                l = node.left  
                if l.val >= maxInPath: 
                    maxInPath = l.val 
                    count += 1 
                queue.append((l,maxInPath))  
            if node.right: 
                r = node.right 
                if r.val >= maxInPath:  
                    maxInPath = r.val 
                    count += 1 
                queue.append((r,maxInPath)) 
            
            
        
        return count 