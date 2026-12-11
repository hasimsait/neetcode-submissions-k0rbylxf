# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        h=ListNode(val=0,next=head)
        ct=1
        t=h
        while ct<k and t:
            ct+=1
            t=t.next
        p=t
        tt=t
        while t.next:
            t=t.next
            ct+=1
        t = h
        tc = 1
        while tc < ct - k:
            t = t.next
            tc += 1
        a, b = p.next, t.next
        if a is not b:
            p.next, t.next = b, a
            a.next, b.next = b.next, a.next
        return h.next
        