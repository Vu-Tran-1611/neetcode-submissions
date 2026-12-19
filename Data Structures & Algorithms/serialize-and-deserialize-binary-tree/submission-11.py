# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        out = [] 
        stack = [root] 
        while stack: 
            curr = stack.pop()
            if curr: 
                out.append(str(curr.val)) 
                stack.append(curr.right) 
                stack.append(curr.left) 
            else: 
                out.append("n") 
        
        return ",".join(out) 
    
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",") 
        self.idx = 0 

        def build(): 
            if self.idx >= len(data): 
                return None 
            if data[self.idx] == "n": 
                self.idx += 1 
                return None
            root = TreeNode(data[self.idx]) 
            self.idx += 1 
            root.left = build() 
            root.right = build() 
            return root 
        
        root = build() 
        return root 



