# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        def preorder(res, root):
            if not root:
                return
            
            res.append(root.val)
            preorder(res, root.left)
            preorder(res, root.right)

        preorder(res, root)

        return res