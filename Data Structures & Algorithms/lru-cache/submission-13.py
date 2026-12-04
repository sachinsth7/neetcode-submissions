class Node:
    def __init__(self,key = 0, value = 0, next= None, prev = None):
        self.key = key
        self.val = value
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.storage = {}
        self.capacity = capacity
        self.left = Node()
        self.right = Node()
        self.left.next = self.right
        self.right.prev = self.left
    
    def insert(self,node):
        previous = self.right.prev
        previous.next = node
        node.prev = previous
        node.next = self.right
        self.right.prev = node
    
    def remove(self, node):
        previous = node.prev
        nxt = node.next
        previous.next = nxt
        nxt.prev = previous

    def get(self, key: int) -> int:
        if key not in self.storage:
            return -1
        node = self.storage[key]
        self.remove(node)
        self.insert(node)
        return node.val


    def put(self, key: int, value: int) -> None:
        if key in self.storage:
            node = self.storage[key]
            node.val = value
            self.remove(node)
            self.insert(node)
            return 
        node = Node(key, value)
        self.storage[key] = node
        self.insert(node)
        if len(self.storage) > self.capacity:
            node = self.left.next
            self.remove(node)
            del self.storage[node.key]
