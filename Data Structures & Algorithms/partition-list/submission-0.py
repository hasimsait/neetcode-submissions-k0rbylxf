# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        s=ListNode()
        l=ListNode()
        ts=s
        tl=l
        t=head
        while t:
            if t.val<x:
                ts.next = t
                ts=ts.next
            else:
                tl.next = t
                tl=tl.next
            t=t.next
        ts.next = l.next
        tl.next = None
        return s.next