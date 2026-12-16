# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        ct,mindist,prevV,prevC,first = 0,float('inf'),head.val,None,None
        while head is not None:
            if head.next and ((head.val>prevV and head.next.val<head.val) or (head.val<prevV and head.next.val>head.val)):
                if prevC is None:
                    first = ct
                else:
                    mindist = min(mindist,ct-prevC)
                prevC = ct
            prevV=head.val
            ct+=1
            head=head.next
        return [-1,-1] if prevC==first else [mindist,prevC-first]
