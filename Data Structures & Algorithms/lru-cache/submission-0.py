class LRUCache:

    class Node:
        def __init__(self, key, val):
            self.key = key
            self.val = val
            self.next = None
            self.prev = None

    def __init__(self, capacity: int):
        self.cap = capacity
        self.left = self.Node(0, 0) # lru
        self.right = self.Node(0, 0) # most recent
        self.left.next = self.right
        self.right.prev = self.left
        self.cache = dict()

    def remove(self, node: Node):
        left, right = node.prev, node.next
        left.next, right.prev = right, left

    def add_front(self, node: Node):
        left, right = self.right.prev, self.right
        left.next, right.prev = node, node
        node.prev, node.next = left, right


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        self.remove(node)
        self.add_front(node)

        return node.val


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        newNode = self.Node(key, value)
        self.add_front(newNode)
        self.cache[key] = newNode

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]

        
