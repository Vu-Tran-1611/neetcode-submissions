# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int: 
        stack = [(root,root.val)] # (root, maxValue from all previous nodes on the same path)
        cnt = 1 

        while stack: 
            node,maxValue = stack.pop()  

            if node.left:  
                left = node.left 
                if left.val >= maxValue: cnt += 1 
                maxLeft = max(left.val,maxValue)
                stack.append((node.left,maxLeft)) 

            if node.right: 
                right = node.right 
                if right.val >= maxValue: cnt += 1 
                maxRight = max(right.val,maxValue)
                stack.append((node.right,maxRight)) 

        return cnt 