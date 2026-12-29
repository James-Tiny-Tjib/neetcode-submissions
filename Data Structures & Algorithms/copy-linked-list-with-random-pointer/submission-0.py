"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # Create Hash Table
        # The key = old node
        # The value = new node
        ht = {}

        # First create the linked list
        curr = head

        # If None, return None:
        if head is None:
            return head
        
        # Define the new current Node (with copy)
        new_curr = Node(head.val, None, head.random)
        # Hash the head to the new head
        ht[head] = new_curr
        new_curr_cp = new_curr

        # For every current node that is not null
        while curr:
            # Set new_next = None
            new_next = None

            # If curr.next is not None, we can copy it
            if curr.next:
                new_next = Node(curr.next.val, None, curr.next.random)
            
            # Hash the curr's next to the newly created next copy
            ht[curr.next] = new_next
            # Set the new_curr to the new curr's next 
            new_curr.next = new_next
            # Advance new_curr
            new_curr = new_curr.next
            
            # Finally advance curr
            curr = curr.next
        
        # Finally in the 2nd Pass, Assign the random pointers to the correct one 
        curr_fix = new_curr_cp

        while curr_fix:
            curr_fix.random = ht[curr_fix.random]
            curr_fix = curr_fix.next

        return new_curr_cp

            
        