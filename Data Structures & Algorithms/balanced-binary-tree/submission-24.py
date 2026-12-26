# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        dp = {}
        def getDepth(node):   
            if node in dp: 
                return dp[node]
            if not node: 
                return 0 
            left =  getDepth(node.left)  
            dp[node.left] = left
            right = getDepth(node.right) 
            dp[node.right] = right 
            
            return 1 + max(left,right) 

        def checkBalanced(node): 
            if not node: 
                return True 
            left = getDepth(node.left)
            right = getDepth(node.right) 
            if abs(left-right) > 1: return False 
            return checkBalanced(node.left) and checkBalanced(node.right) 
 
        return checkBalanced(root) 
        
#       1
#      / \ 
#     3   4 
#    / \ 