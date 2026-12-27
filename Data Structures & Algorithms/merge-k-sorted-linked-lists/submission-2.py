# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = [(l.val, i, l) for i, l in enumerate(lists) if l]
        heapq.heapify(heap)

        dummy = res = ListNode()

        while heap:
            val, i, node = heapq.heappop(heap)
            res.next = node
            res = res.next

            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))

        return dummy.next