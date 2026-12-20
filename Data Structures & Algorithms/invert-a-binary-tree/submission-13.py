# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def bfs(root): 
            if root is None: return 
            queue = deque([root]) 
            res = [] 

            while queue: 
                node = queue.popleft() 
                res.append(node) 
                if node.left: 
                    queue.append(node.left)
                if node.right: 
                    queue.append(node.right)  

            return res 
        res = bfs(root) 
        if res == None: return None
        for i in range(math.floor(len(res)/2)-1,-1,-1): 
            
            temp = res[i]
            l = 2*i + 1 
            r = 2*i + 2 
            if r < len(res)/2:   
                temp.left = res[r] 
            else: temp.left = None 
            if l < len(res)/2: 
                temp.right = res[l]
            else: temp.right = None 
        return root 




