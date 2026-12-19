# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        s=[root]
        seen=set()
        while s:
            pl=s.pop()
            if not pl:
                continue
            if k-pl.val in seen:
                return True
            seen.add(pl.val)
            s.append(pl.left)
            s.append(pl.right)
        return False
