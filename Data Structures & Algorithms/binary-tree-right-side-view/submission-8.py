# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]: 
        if not root: return []
        queue = deque([(root)]) 
        level = []
        while queue: 
            levelSize = len(queue) 
            tmp =[] 
            for _ in range(levelSize): 
                node = queue.popleft() 
                tmp.append(node.val)
                if node.left: queue.append(node.left) 
                if node.right: queue.append(node.right) 
            level.append(tmp) 
        output = []
        for l in level: 
            output.append(l[-1]) 
        
        return output
