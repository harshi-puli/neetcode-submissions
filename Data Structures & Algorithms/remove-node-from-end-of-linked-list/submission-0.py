# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length, curr = 0, head
        while curr:
            length += 1
            curr = curr.next

        r = length - n  # 0-based index of the node to remove

        if r == 0:
            return head.next

        curr, i = head, 0
        
        while i < r - 1 and curr.next:
            curr = curr.next
            i += 1
        
        curr.next = curr.next.next

        return head