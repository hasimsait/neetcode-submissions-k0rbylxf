# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        a=[]
        b=[]
        def c(li,r):
            if not r:
                return
            if not r.left and not r.right:
                li.append(r.val)
                return
            c(li,r.left)
            c(li,r.right)
            return
        c(a,root1)
        c(b,root2)
        if len(a)!=len(b):
            return False
        for i in range(len(a)):
            if a[i]!=b[i]:
                return False
        return True
