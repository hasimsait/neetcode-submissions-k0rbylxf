# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head is None:
            return head
        ct=0
        t=head
        while t:
            t=t.next
            ct+=1
        t=head
        k%=ct
        if k==0:
            return head
        c=1
        while c<ct-k:
            t=t.next
            c+=1
        hn=t.next
        t.next=None
        t=hn
        while t.next:
            t=t.next
        t.next=head
        return hn
