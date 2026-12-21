# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def invertChildren(root):
                if (not root) or (not root.left and not root.right):
                    return root
                elif root.left and not root.right:
                    root.left, root.right = root.right, root.left
                else:
                    root.left, root.right = root.right, root.left
                invertChildren(root.left)
                invertChildren(root.right)
                
        invertChildren(root)
        return root