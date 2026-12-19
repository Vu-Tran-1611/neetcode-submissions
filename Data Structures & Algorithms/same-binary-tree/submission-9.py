# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        q1 = deque([p]) 
        q2 = deque([q])
        res1 = [] 
        res2 = []
        while q1 and q2: 
            n1 = q1.popleft() 
            n2 = q2.popleft() 
            if n1: 
                res1.append(n1.val)   
                q1.append(n1.left) 
                q1.append(n1.right)
            else: 
                res1.append(None)
            if n2: 
                res2.append(n2.val)   
                q2.append(n2.left) 
                q2.append(n2.right)
            else: 
                res2.append(None)

        if q1 or q2: 
            return False 
        
        return res1 == res2
