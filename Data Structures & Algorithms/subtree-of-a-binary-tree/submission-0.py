# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        hset = set()
        rootStack = [root] 
       

        while rootStack: 
            node = rootStack.pop() 
            hset.add(node)
            if node.right: 
                rootStack.append(node.right) 
            if node.left: 
                rootStack.append(node.left) 

        return subRoot in hset 


