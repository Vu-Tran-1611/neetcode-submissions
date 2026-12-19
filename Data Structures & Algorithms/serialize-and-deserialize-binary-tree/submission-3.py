# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec: 
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        stack = [root] 
        s = []
        while stack: 
            node = stack.pop()  
            if node: 
                s.append(str(node.val))
                stack.append(node.right) 
                stack.append(node.left) 
            else: s.append("N")
        return ",".join(s)
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:  
        print(data)
        data = data.split(",")
        self.i = 0 
        def buildTree(): 
            if self.i < len(data) and data[self.i] != "N": 
                root = TreeNode(val = int(data[self.i])) 
                self.i += 1 
                root.left = buildTree() 
                root.right = buildTree() 
                return root 
            else:
                self.i += 1 
                return None   
        root = buildTree() 
        return root 
