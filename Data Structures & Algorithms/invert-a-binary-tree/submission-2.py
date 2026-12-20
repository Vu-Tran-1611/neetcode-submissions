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
                    if not node.right: 
                        queue.append(node.right)
                if node.right: 
                    queue.append(node.right)  
                    if not node.left: 
                        queue.append(node.left)

            return res 
        res = bfs(root) 
        if res == None: return None
        for i in range(math.floor(len(res)/2)-1,-1,-1): 
            print(i)
            temp = res[i]
            l = 2*i + 1 
            r = 2*i + 2 
            temp.left = res[r]
            temp.right = res[l]
        
        return root 




