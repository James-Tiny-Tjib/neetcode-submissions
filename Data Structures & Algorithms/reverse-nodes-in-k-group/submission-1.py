# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        # Set a dummy Node
        dummy = ListNode(0, head)

        # Save the group's previous node
        # bc it'll be used when it's next will turn from start -> end
        # it's next will be reassigned to the start of the new group
        groupPrev = dummy

        # Just keep going
        while True:

            # Function to get the kth node
            kth = self.getKth(groupPrev, k)

            # If its none, we've reached the end. break
            if not kth:
                break
            
            # Get the next node
            groupNext = kth.next

            #reverse the list
            prev, curr = kth.next, groupPrev.next
            while curr != groupNext:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp

            # Save the next 
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev = tmp
        
        return dummy.next

            

    
    def getKth(selg, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr