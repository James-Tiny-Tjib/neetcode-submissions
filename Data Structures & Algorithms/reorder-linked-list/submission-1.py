# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def aux(self, head_ptr, curr, length: int):
        # Iterate until the end
        if curr.next is not None:
            head_ptr, remaining = self.aux(head_ptr, curr.next, length + 1)

        # Set initial remaining number once we reach the end
        if curr.next is None:
            remaining = length // 2
        
        # If remaining > 0, we need to put the last node in
        if remaining > 0:
            remaining -= 1
            head_ptr_next = head_ptr.next
            head_ptr.next = curr
            curr.next = head_ptr_next
            return head_ptr_next, remaining

        elif remaining == 0:
            curr.next = None
            return (None, -1)
        else:
            return (None, -1)


    def reorderList(self, head: Optional[ListNode]) -> None:
        og_head = head
        if head is None or head.next is None:
            return
        self.aux(head, head, 0)