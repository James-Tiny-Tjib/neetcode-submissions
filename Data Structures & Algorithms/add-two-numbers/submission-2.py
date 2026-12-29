# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        # We can set it to l1 since it's 100% not None
        head = l1
        # Set Carry
        carry = 0
        # Set the current to the head
        curr = head
        # Set next_ptr to None
        next_ptr = None

        # Go through the while loop
        while curr:

            # Collect sum
            sum = 0

            # For each list, we need to check if its not None
            # We'll first take their value and add it to sum
            # Then we just need any list with the next_ptr not being null
            # Then update each head.
            if l1 is not None:
                sum += l1.val
                if l1.next is not None:
                    next_ptr = l1.next
                l1 = l1.next

            if l2 is not None:
                sum += l2.val
                if l2 is not None:
                    next_ptr = l2.next
                l2 = l2.next

            # Add the carry back in
            sum += carry
            # Set the curr value to the sum
            curr.val = sum % 10
            # Save the carry
            carry = sum // 10

            # The way we set up the next_ptr logic above is that if next_ptr is None, then both l1 & l2 is None in the next iter
            # We have 2 edge cases
            if next_ptr is None: 
                # Edge 1: We have Carry. Though l1 and l2 are 0 in the next iter,
                # our carry still needs another node, so we set it up
                if carry == 1:
                    next_ptr = ListNode(1, None)
                # Edge 2: Otherwise we should have no next digit and we can break
                # out the loop imediately
                else:
                    break

            # Otherwise, just set the next node to whatever we had
            curr.next = next_ptr
            curr = curr.next

            # but remember to reset the flag to None
            next_ptr = None
        
        return head
