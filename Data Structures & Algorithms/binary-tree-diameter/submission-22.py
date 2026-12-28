# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int: 
        # dp[node]: node's height and maximum diameter obtained by node's subtree 
        #           with or without node
        dp = {None: (0,0)} # node: (height, best diameter) 
        stack = [root] 

        while stack: 
            node = stack[-1] 
            if node.right and node.right not in dp: stack.append(node.right) 
            elif node.left and node.left not in dp: stack.append(node.left) 
            else:  
                node = stack.pop()
                lh,ld = dp[node.left] 
                rh,rd = dp[node.right] 
                dp[node] = (1 + max(lh,rh),max(ld,rd,lh + rh))  
        
        return dp[root][1]