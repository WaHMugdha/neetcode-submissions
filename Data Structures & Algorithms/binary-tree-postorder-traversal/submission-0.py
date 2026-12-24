# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        def postorder(res, root):
            if not root:
                return
            
            postorder(res, root.left)
            postorder(res, root.right)
            res.append(root.val)

        postorder(res, root)

        return res
        