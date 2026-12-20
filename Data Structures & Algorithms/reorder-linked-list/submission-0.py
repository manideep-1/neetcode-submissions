# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        s,f=head,head.next
        while f and f.next:
            s=s.next
            f=f.next.next
        second=s.next
        p=None
        s.next=None
        while second:
            n=second.next
            second.next=p
            p=second
            second=n
            
        first,second=head,p
        while second:
            t1,t2=first.next,second.next
            first.next=second
            second.next=t1
            first,second=t1,t2
        