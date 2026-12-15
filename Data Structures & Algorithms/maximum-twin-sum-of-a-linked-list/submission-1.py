# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        ct=0
        t=head
        while t:
            ct+=1
            t=t.next
        cct=0
        t=head
        while t and cct<ct//2:
            t=t.next
            cct+=1
        p=None
        while t:
            l=t.next
            t.next=p
            p=t
            t=l
        m=float('-inf')
        while p:
            m=max(p.val+head.val,m)
            head=head.next
            p=p.next
        return m

