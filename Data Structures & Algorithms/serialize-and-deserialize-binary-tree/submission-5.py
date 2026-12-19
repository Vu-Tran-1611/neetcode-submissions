# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    # 1,2,N,N,3,4,N,N,5,N,N
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        s = []
        stack = [root] 
        while stack: 
            node = stack.pop()
            if node: 
                s.append(str(node.val))
                stack.append(node.right) 
                stack.append(node.left) 
            else: 
                s.append("N") 
        
        return ",".join(s)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]: 
        self.idx = 0 
        s = data.split(",")
        def buildTree():  
            if self.idx < len(s) and s[self.idx] != "N": 
                val = int(s[self.idx]) 
                root = TreeNode(val) 
                self.idx += 1 
                root.left = buildTree()
                root.right = buildTree() 
                return root 
            else: 
                self.idx += 1 
                return None 
        
        return buildTree() 

