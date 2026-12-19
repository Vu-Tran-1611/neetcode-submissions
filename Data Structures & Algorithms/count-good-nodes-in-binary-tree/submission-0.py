# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        stack = [root] 
        count = 1 
        maxInPath = {root:root.val}
        while stack: 
            node = stack.pop() 
            if node.right: 

                r = node.right
                stack.append(r)

                if r.val >= maxInPath[node] : 
                    maxInPath[r] = r.val 
                    count +=1 
                else: maxInPath[r] = maxInPath[node]

            if node.left: 

                l = node.left
                stack.append(l)

                if l.val >= maxInPath[node] : 
                    maxInPath[l] = l.val 
                    count +=1 
                else:  maxInPath[l] = maxInPath[node]

        return count
            
                
        