# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        # Set curr to the head
        curr = head

        # Save tail
        tail = None

        # first flag
        first = True

        # save the head
        res = head

        # Just keep going until we reach the end of the list
        while curr:

            # Start counting the nodes
            count = k

            # save subhead for reversal
            sub_head = curr
            sub_head_cp = curr
            
            # Get to the end
            while curr and count > 1:
                curr = curr.next
                count -= 1

            # If curr = None, we stop editting, and outer will break out too
            if not curr:
                break

            # atm, curr is at the tail of the sub_list
            
            # Now reverse until that point
            prev = None
            temp = None
            group_next = curr.next
            prev = None
            while sub_head != group_next:
                temp = sub_head.next
                sub_head.next = prev
                prev = sub_head
                sub_head = temp
            
            # prev is the new head

            # Activate it only once
            # Since the head has no next, only set that 
            if first:
                first = False
                res = prev
            else:
                tail.next = prev
            
            tail = sub_head_cp
            
            sub_head_cp.next = temp
            curr = temp


        return res

            


