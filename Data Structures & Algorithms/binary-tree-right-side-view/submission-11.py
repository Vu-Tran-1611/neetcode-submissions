# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]: 
        if not root: return []
        queue = deque([root]) 
        tmp = [] 

        while queue: 
            rightMost = None
            size = len(queue) 
            for _ in range(size): 
                node = queue.popleft() 
                rightMost = node.val 
                if node.left: 
                    queue.append(node.left) 
                if node.right: 
                    queue.append(node.right) 
            if rightMost != None: 
                tmp.append(rightMost) 

        return tmp 
            

        