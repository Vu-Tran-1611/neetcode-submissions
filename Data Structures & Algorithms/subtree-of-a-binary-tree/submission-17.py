# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def checkSameTree(tree,subTree): 
            if not tree and not subTree: return True
            if not tree or not subTree or tree.val != subTree.val: return False 

            return (checkSameTree(tree.left,subTree.left) and 
                    checkSameTree(tree.right,subTree.right))
 
        def checkSubTree(tree,subTree):  
            if not subTree: return True 
            if not tree: return False 
            if checkSameTree(tree,subTree): 
                return True 
            return checkSubTree(tree.left,subTree) or checkSubTree(tree.right,subTree)
            
        
        return checkSubTree(root,subRoot) 

        