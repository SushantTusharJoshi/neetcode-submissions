class Node:
    def __init__(self, key, val):
        self.key, self.val = key,val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.left, self.right = Node(0,0),Node(0,0)
        self.left.next = self.right
        self.right.prev = self.left
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        
        node.prev.next = node.next
        node.next.prev = node.prev
        
        last = self.right.prev
        last.next = node
        node.prev = last
        node.next = self.right
        self.right.prev = node
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            old = self.cache[key]
            old.prev.next = old.next
            old.next.prev = old.prev
        node = Node(key, value)
        self.cache[key] = node
        last = self.right.prev
        last.next = node
        node.prev = last
        node.next = self.right
        self.right.prev = node
        if len(self.cache) > self.capacity:
            lru = self.left.next
            lru.prev.next = lru.next
            lru.next.prev = lru.prev
            del self.cache[lru.key]

            
