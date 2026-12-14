# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def reverseOddLevels(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        n = defaultdict(list)
        def bf(r,l):
            if not r:
                return
            if l%2==1:
                n[l].append(r.val)
            bf(r.left,l+1)
            bf(r.right,l+1)
        def sw(r,l):
            if not r:
                return
            if l%2==1:
                r.val = n[l][-1]
                n[l].pop(len(n[l])-1)
            sw(r.left,l+1)
            sw(r.right,l+1)
        bf(root,0)
        sw(root,0)
        return root
