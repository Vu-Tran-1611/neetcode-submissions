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
        out = [] 

        while queue: 
            size = len(queue) 
            level = [] 

            for _ in range(size): 
                node = queue.popleft() 
                level.append(node.val) 

                if node.left: 
                    queue.append(node.left) 
                if node.right: 
                    queue.append(node.right) 

            out.append(level)  
        res = []
        for l in out:
            res.append(l[-1]) 
        
        return res 
        