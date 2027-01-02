# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced, _ = self.aux(root)
        return balanced
    
    def aux(self, root):
        
        if not root:
            return (True, 0)
        
        l_isBalanced, l_height = self.aux(root.left)
        r_isBalanced, r_height = self.aux(root.right)

        height_diff = abs(l_height - r_height)
        return (l_isBalanced and r_isBalanced and height_diff <=1, max(l_height, r_height) + 1)
