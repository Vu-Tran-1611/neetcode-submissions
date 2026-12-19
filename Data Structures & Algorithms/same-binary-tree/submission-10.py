# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pQueue = deque([p]) 
        qQueue = deque([q]) 
        pArr = []
        qArr = []

        while pQueue and qQueue: 
            pNode = pQueue.popleft() 
            qNode = qQueue.popleft() 
            if pNode: 
                pQueue.append(pNode.left) 
                pQueue.append(pNode.right)
                pArr.append(pNode.val) 
            else: 
                pArr.append(None) 
            if qNode: 
                qQueue.append(qNode.left) 
                qQueue.append(qNode.right) 
                qArr.append(qNode.val) 
            else: 
                qArr.append(None) 

        if pQueue or qQueue: return False  
        return pArr == qArr
