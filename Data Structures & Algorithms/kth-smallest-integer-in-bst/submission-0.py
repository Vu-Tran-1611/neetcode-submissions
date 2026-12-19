# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        nodeList = []
        def inOrder(root):  
            nonlocal nodeList
            if root == None: return 
            inOrder(root.left) 
            nodeList.append(root.val)
            inOrder(root.right) 
        
        inOrder(root)
        return nodeList[k-1]  

