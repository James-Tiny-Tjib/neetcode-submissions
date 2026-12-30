class ListNode:
    def __init__(self, key=0, val=0, next=None, prev = None):
        self.key = key    
        self.val = val
        self.next = next
        self.prev = prev

# Fixed implementation

class LRUCache:
        
    def __init__(self, capacity: int):
        # Define a hash table, 
        # how many nodes we can add until it falls out of cache
        # head pointer
        # tail pointer
        self.ht = {}
        self.capacity = capacity
        self.head = None
        self.tail = None
        
    # Get Function: Return the value, but if it exists, move the key Node to the end of the list
    def get(self, key: int) -> int:
        res = -1
        if self.ht.get(key, -1) != -1:
            res = self.ht[key].val

            # Case 1: Current node is self.tail
            # Skip everything entirely 
            if self.ht[key] == self.tail:
                pass
            # Case 2: Current node is self.head
            elif self.ht[key] == self.head:

                # Fix the head
                self.head = self.head.next
                self.head.prev = None

                # Move the current to the tail
                self.tail.next = self.ht[key]
                # Assign the previous of current node to the tail
                self.ht[key].prev = self.tail
                # Assign the tail to the current node
                self.tail = self.ht[key]
                # Finally set the self.tail.next = None
                self.tail.next = None

            # Case 3: Its a middle Node
            else:
                # Assign prev's next point to next to jump the current node
                self.ht[key].prev.next = self.ht[key].next
                # Assign next's prev point to the previous
                self.ht[key].next.prev = self.ht[key].prev

                # Move the current to the tail
                self.tail.next = self.ht[key]
                # Assign the previous of current node to the tail
                self.ht[key].prev = self.tail
                # Assign the tail to the current node
                self.tail = self.ht[key]
                 # Finally set the self.tail.next = None
                self.tail.next = None

        return res
    
    # Put Function: if value is touched, move it to the end of the list   
    def put(self, key: int, value: int) -> None:

        # Case 1: key is already in the LRU
        if self.ht.get(key, -1) != -1:
            if self.ht[key] == self.tail:
               self.ht[key].val = value
            elif self.ht[key] == self.head:
                self.ht[key].val = value
                # Fix the head
                self.head = self.head.next
                self.head.prev = None
                # Move the current to the tail
                self.tail.next = self.ht[key]
                # Assign the previous of current node to the tail
                self.ht[key].prev = self.tail
                # Assign the tail to the current node
                self.tail = self.ht[key]
                # Finally set the self.tail.next = None
                self.tail.next = None
            else:
                self.ht[key].val = value
                # Assign prev's next point to next to jump the current node
                self.ht[key].prev.next = self.ht[key].next
                # Assign next's prev point to the previous
                self.ht[key].next.prev = self.ht[key].prev

                # Move the current to the tail
                self.tail.next = self.ht[key]
                # Assign the previous of current node to the tail
                self.ht[key].prev = self.tail
                # Assign the tail to the current node
                self.tail = self.ht[key]
                 # Finally set the self.tail.next = None
                self.tail.next = None
        
        # Case 2: There is enough space
        elif len(self.ht) < self.capacity:
            new_Node = ListNode(key, value, None, self.tail)

            if self.head is None:
                self.head = new_Node
                self.tail = new_Node
            else:
                self.tail.next = new_Node
                self.tail = new_Node
                
            self.tail.next = new_Node
            self.tail = new_Node
            self.ht[key] = new_Node
        
        # Case 3: The head needs to come off and a new node must be placed
        else:
            # Same Logic as before
            new_Node = ListNode(key, value, None, self.tail)
            self.tail.next = new_Node
            self.tail = new_Node
            self.ht[key] = new_Node

            # Remove the Head:
            # Fix the head
            self.ht.pop(self.head.key)
            self.head = self.head.next
            self.head.prev = None
