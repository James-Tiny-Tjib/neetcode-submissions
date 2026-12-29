"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

# The idea is isolating the 2 while loops to 2 different responsibilities: Making List + Hash AND setting pointers 

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # This None: None covers the edge case where if the list is Null
        oldToCopy = {None: None}
        cur = head
        while cur:
            # Make the Copy
            copy = Node(cur.val)
            # Make the Hashset
            oldToCopy[cur] = copy
            # Advance the LL
            cur = cur.next
        
        cur = head
        while cur:
            # Get the Copy
            copy = oldToCopy[cur]
            # Set the copy.next to the new version of cur.next
            copy.next = oldToCopy[cur.next]
            # Set the copy.random to to the new version of cur.random
            copy.random = oldToCopy[cur.random]
            # Advance the LL
            cur = cur.next
        
        # Finally instead of saving the new head, we can just extract it from oldToCopy
        return oldToCopy[head]
