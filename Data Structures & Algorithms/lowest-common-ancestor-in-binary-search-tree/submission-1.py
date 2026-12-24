# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def search(ancestor, root):
            if not root:
                return ancestor
            if max(p.val, q.val) >= root.val and min(p.val, q.val) <= root.val:
                return root
            if p.val < root.val and q.val < root.val:
                return search(root.left, root.left)
            else:
                return search(root.right, root.right)
        return search(root, root)