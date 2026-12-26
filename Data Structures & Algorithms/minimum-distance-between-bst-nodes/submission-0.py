# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        p=float('-inf')
        m=float('inf')
        def s(n):
            nonlocal p,m
            if not n:
                return
            s(n.left)
            m=min(m,n.val-p)
            p=n.val
            s(n.right)
        s(root)
        return m