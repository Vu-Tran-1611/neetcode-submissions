# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        queue = deque([(root)]) 
        level = []
        while queue: 
            levelSize = len(queue) 
            tmp =[] 
            for _ in range(levelSize): 
                node = queue.popleft() 
                tmp.append(node.val if node else None) 
                if node: 
                    queue.append(node.left) 
                    queue.append(node.right) 
            level.append(tmp) 
        
        output = []
        for l in level: 
            for node in range(len(l)-1,-1,-1): 
                if l[node] != None: 
                    output.append(l[node])
                    break 
        
        return output 
