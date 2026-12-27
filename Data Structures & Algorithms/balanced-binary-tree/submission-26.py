# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root: return True
        # dp[node]: maximum height of formed by the subtree including node 
        dp = {None:0} 
        stack = [root] 
        
        while stack: 
            node = stack[-1] 
            if node.left and node.left not in dp: stack.append(node.left) 
            elif node.right and node.right not in dp: stack.append(node.right) 
            else: 
                node = stack.pop()
                lh,rh = dp[node.left],dp[node.right] 
                if abs(lh-rh) > 1 : return False 
                dp[node] = 1 + max(lh,rh) 
        
        return True 
