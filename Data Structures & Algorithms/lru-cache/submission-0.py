class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.head = ListNode('Head')
        self.tail = ListNode('Tail')
        self.head.next = self.tail
        self.tail.prev = self.head
        self.capacity = capacity
        

    def get(self, key: int) -> int:
        if key in self.cache:
            val, node = self.cache[key]
            self._remove(node)
            self._insert(node)
            return val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key] = (value, self.cache[key][1])
            node = self.cache[key][1]
            self._remove(node)
        else:
            self.capacity -= 1
            node = ListNode(key)
            self.cache[key] = (value, node)
        self._insert(node)
        if self.capacity < 0:
            key = self.tail.prev.val
            self._remove(self.tail.prev)
            self.cache.pop(key)
            self.capacity += 1

    def _insert(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next = node
        node.next.prev = node

        

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        
