# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        stack = [root] 
        mp = {root: root.val} 
        count = 1 

        while stack: 
            node = stack.pop() 
            if node.right: 
                r = node.right
                stack.append(r)
                if r.val >= mp[node]: 
                    count += 1 
                    mp[r] = r.val 
                else: mp[r] = mp[node] 
            
            if node.left: 
                l = node.left 
                stack.append(l) 
                if l.val >= mp[node]: 
                    count += 1 
                    mp[l] = l.val 
                else: mp[l] = mp[node] 
        return count 