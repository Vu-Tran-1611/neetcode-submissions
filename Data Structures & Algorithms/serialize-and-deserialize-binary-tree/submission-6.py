# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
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
        s = data.split(",") 
        self.idx = 0 
        def buildTree(): 
            if self.idx < len(s) and s[self.idx] != "N": 
                val = int(s[self.idx]) 
                self.idx += 1 
                root = TreeNode(val) 
                root.left = buildTree() 
                root.right = buildTree() 
                return root 
            else: 
                self.idx += 1 
                return None 
        
        return buildTree()