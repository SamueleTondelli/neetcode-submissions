class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.nodes = {}
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def remove(self, key: int):
        if key in self.nodes:
            prev = self.nodes[key].prev
            next = self.nodes[key].next
            prev.next = next
            next.prev = prev
            del self.nodes[key]
    
    def move_to_tail(self, key: int):
        if key in self.nodes:
            prev = self.nodes[key].prev
            next = self.nodes[key].next
            prev.next = next
            next.prev = prev
            self.tail.prev.next = self.nodes[key]
            self.nodes[key].prev = self.tail.prev
            self.nodes[key].next = self.tail
            self.tail.prev = self.nodes[key]
    
    def pop_head(self):
        key = self.head.next.key
        self.remove(key)

    def get(self, key: int) -> int:
        if key in self.nodes:
            self.move_to_tail(key)
            return self.nodes[key].value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            self.nodes[key].value = value
            self.move_to_tail(key)
        else:
            self.nodes[key] = Node(key, value)
            self.tail.prev.next = self.nodes[key]
            self.nodes[key].prev = self.tail.prev
            self.nodes[key].next = self.tail
            self.tail.prev = self.nodes[key]
        
        if len(self.nodes) > self.capacity:
            self.pop_head()

        
