# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pQueue = deque( [p] ) 
        qQueue = deque( [q] )

        pRes = [] 
        qRes = [] 

        while pQueue and qQueue: 
            pNode = pQueue.popleft()
            qNode = qQueue.popleft()

            pRes.append(pNode.val if pNode else None) 
            qRes.append(qNode.val if qNode else None) 

            if pNode:
                pQueue.append(pNode.left)  
                pQueue.append(pNode.right)  

            if qNode: 
                qQueue.append(qNode.left)   
                qQueue.append(qNode.right)  


        if pQueue or qQueue: return False 
        if pRes == qRes: return True
        return False 