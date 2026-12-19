# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        stack = [root] 
        maxInPath = {root:root.val} 
        count = 1 
        while stack: 
            node = stack.pop() 

            if node.right: 
                r = node.right  
                stack.append(r)
                if r.val >= maxInPath[node]:
                    count += 1 
                    maxInPath[r] = r.val  
                else: maxInPath[r] = maxInPath[node]

            if node.left: 
                l = node.left 
                stack.append(l) 
                if l.val >= maxInPath[node]: 
                    count += 1 
                    maxInPath[l] = l.val 
                else: maxInPath[l] = maxInPath[node] 
        
        return count 
