# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        cnt = 1 
        queue = deque([ (root,root.val) ]) # pair: node,maxVal
 
        while queue: 
            node,maxVal = queue.popleft() 

            if node.left: 
                l = node.left 
                if l.val >= maxVal: 
                    cnt += 1 
                    queue.append((l,l.val)) 
                else: 
                    queue.append((l,maxVal))
            if node.right:  
                r = node.right 
                if r.val >= maxVal: 
                    cnt += 1 
                    queue.append((r,r.val)) 
                else: 
                    queue.append((r,maxVal))

        return cnt 