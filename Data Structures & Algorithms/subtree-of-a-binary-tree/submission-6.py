# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        truth = False
        if not root and subRoot:
            return False
        
        def dfsCompare(root, subRoot):
            if not root and not subRoot:
                return True
            if not root or not subRoot:
                return False
            if root.val != subRoot.val:
                return False
            
            return dfsCompare(root.left, subRoot.left) and dfsCompare(root.right, subRoot.right)

        def dfs(root):
            nonlocal truth
            if not root:
                return 
            dfs(root.left)
            dfs(root.right)
            if root.val == subRoot.val:
                truth = truth or dfsCompare(root, subRoot)
            return truth
        dfs(root)
        
        return truth