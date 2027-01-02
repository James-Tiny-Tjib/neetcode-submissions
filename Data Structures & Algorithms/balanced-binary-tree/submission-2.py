# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# 

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.aux(root) != -1

    def aux(self, root):
        if not root:
            return 0

        l_height = self.aux(root.left)
        if l_height == -1:
            return -1

        r_height = self.aux(root.right)
        if r_height == -1:
            return -1

        if abs(l_height - r_height) > 1:
            return -1

        return max(l_height, r_height) + 1
        