# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        sp,fp = head, head.next

        while fp and fp.next:
            sp  = sp.next
            fp = fp.next.next
        
        sec = sp.next
        prev = sp.next = None
        while sec:
            tmp = sec.next
            sec.next = prev
            prev = sec
            sec = tmp

        first,sec = head,prev
        while sec:
            tmp1,tmp2 = first.next,sec.next
            first.next = sec
            sec.next = tmp1
            first,sec = tmp1,tmp2



        