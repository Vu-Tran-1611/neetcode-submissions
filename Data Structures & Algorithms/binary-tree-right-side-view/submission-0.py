# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root == None: return [] 
        queue = deque( [root] ) 
        levels =[]
        while queue: 
            levelSize = len(queue) 
            temp = []
            for _ in range(levelSize): 
                node = queue.popleft() 
                temp.append(node) 
                if node.left: 
                    queue.append(node.left) 
                if node.right: 
                    queue.append(node.right) 
            levels.append(temp)
 
        res = [] 
        for l in levels: 
            res.append(l[-1].val) 
            
        return res 