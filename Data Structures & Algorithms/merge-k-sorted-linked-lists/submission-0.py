# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class NW:
    def __init__(self,node):
        self.node=node
    def __lt__(self,other):
        return self.node.val < other.node.val

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists)==0:
            return None
        d=ListNode(0)
        curr=d
        minH=[]
        for l in lists:
            if l:
                heapq.heappush(minH,NW(l))
        while minH:
            nw=heapq.heappop(minH)
            curr.next=nw.node
            curr=curr.next
            if nw.node.next:
                heapq.heappush(minH,NW(nw.node.next))
        return d.next



        