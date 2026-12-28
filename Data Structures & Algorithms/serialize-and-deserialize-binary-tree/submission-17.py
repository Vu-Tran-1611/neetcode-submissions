# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        output = [] 
        stack = [root] 
        while stack: 
            node = stack.pop() 
            if node: 
                output.append(str(node.val))
                stack.append(node.right)
                stack.append(node.left)  
            else: 
                output.append("N")
        return ",".join(output)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]: 
        self.idx = 0 
        data = data.split(",")
        def buildTree():    

            if self.idx >= len(data): 
                return None
            if data[self.idx] == 'N':  
                self.idx += 1 
                return None  

            root = TreeNode(int(data[self.idx])) 
            self.idx += 1 
            root.left = buildTree() 
            root.right = buildTree()  

            return root  

        return buildTree()




    #       1 
    #    2      3 
    #  N    N  4  5    
