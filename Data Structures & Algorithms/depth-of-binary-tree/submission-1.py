# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# Recursion Method (OCaml Style)

# class Solution:
#     def maxDepth(self, root: Optional[TreeNode]) -> int:
#         return self.aux(root, 0)
        
    
#     def aux(self, root, d):
#         if root:
#             lmax = self.aux(root.left, d)
#             rmax = self.aux(root.right, d)
#             return 1 + max(lmax,rmax)
#         return 0


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max (self.maxDepth(root.left), self.maxDepth(root.right))
        

        
