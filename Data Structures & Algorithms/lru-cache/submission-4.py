class Node:
    def __init__(self, key=0, val=0, prev=None, next=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.vals = {}
        self.capacity = capacity
        self.length = 0
        self.right = Node()
        self.left = Node()
        self.right.prev = self.left
        self.left.next = self.right
    
    def remove(self, node):
        node.next.prev = node.prev
        node.prev.next = node.next
    
    def insert(self, node):
        prev = self.right.prev
        
        prev.next = node
        node.prev = prev
        
        node.next = self.right
        self.right.prev = node

    def get(self, key: int) -> int:
        node = self.vals[key] if key in self.vals else None
        if node:
            self.remove(node)
            self.insert(node)
        return self.vals[key].val if node else -1
        
    def put(self, key: int, value: int) -> None:
        if key not in self.vals:
            self.vals[key] = Node(key, value)
            self.insert(self.vals[key])
            self.length += 1
        else:
            self.vals[key].val = value
            self.remove(self.vals[key])
            self.insert(self.vals[key])
        
        if self.length > self.capacity:
            node = self.left.next
            self.remove(node)
            self.length -= 1
            del self.vals[node.key]


        
