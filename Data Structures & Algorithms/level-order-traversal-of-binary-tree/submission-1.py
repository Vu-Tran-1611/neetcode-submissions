# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = [] 
        queue = deque([ root ]) 
        while queue: 
            levelSize = len(queue)
            level = []
            for _ in range(levelSize): 
                node = queue.popleft() 
                level.append(node.val if node else None) 

                if node and node.left: 
                    queue.append(node.left)
                    
                if node and node.right: 
                    queue.append(node.right) 

            res.append(level)

        return res 