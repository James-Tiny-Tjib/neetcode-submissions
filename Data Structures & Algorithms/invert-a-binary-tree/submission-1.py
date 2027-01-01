# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        return self.post_order(root)

    def post_order (self, node):
        if node:
            self.post_order(node.left)
            self.post_order(node.right)
            tmp = node.left
            node.left = node.right
            node.right = tmp
        return node
