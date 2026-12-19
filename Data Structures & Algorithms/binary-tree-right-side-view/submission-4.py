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
        res = []
        while queue: 
            size = len(queue) 
            levels = [] 
            for _ in range(size): 
                node = queue.popleft() 
                levels.append(node.val) 
                if node.left: queue.append(node.left) 
                if node.right: queue.append(node.right)  
            res.append(levels)
        
        out = [levels[-1] for levels in res]  

        return out 
