# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev = None
        nth = head
        next = None if nth is None else nth.next

        curr = head
        for _ in range(n):
            if curr is None:
                return head
            curr = curr.next
        
        while curr is not None:
            curr = curr.next
            prev = nth
            nth = next
            next = next.next
        
        if prev is not None:
            prev.next = next
            return head
        else:
            return next

        