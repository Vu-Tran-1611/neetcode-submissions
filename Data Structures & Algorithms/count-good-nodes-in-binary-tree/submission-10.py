# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        mp = {root: root.val} 
        cnt = 1 
        stack = [root] 

        while stack: 
            node = stack.pop()
            if node.right: 
                r = node.right 
                if r.val >= mp[node]: 
                    cnt += 1 
                    mp[r] = r.val 
                else: 
                    mp[r] = mp[node] 
                stack.append(r) 
            if node.left:
                l = node.left 
                if l.val >= mp[node]: 
                    cnt += 1 
                    mp[l] = l.val 
                else: 
                    mp[l] = mp[node] 
                stack.append(l)
        return cnt 