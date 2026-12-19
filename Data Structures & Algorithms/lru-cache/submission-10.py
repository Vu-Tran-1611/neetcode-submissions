class Node: 
    def __init__(self,key=-1,value=-1,next = None,prev = None): 
        self.key = key 
        self.val = value
        self.next = next 
        self.prev = prev 

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity 
        self.head = Node() 
        self.tail = Node() 
        self.head.next = self.tail 
        self.tail.prev = self.head 
        self.cache = {} # key: Node 

    def remove(self,node): 
        prev,nxt = node.prev,node.next 
        prev.next = nxt 
        nxt.prev =prev 

    def insert(self,node):  
        prev = self.tail.prev 
        prev.next = node 
        self.tail.prev = node 
        node.prev = prev 
        node.next = self.tail 

    def get(self, key: int) -> int:
        if key not in self.cache: return -1 
        node = self.cache[key] 
        self.remove(node)
        self.insert(node) 
        return node.val

    def put(self, key: int, value: int) -> None: 
        if key in self.cache: 
            node = self.cache[key] 
            self.remove(node) 
        
        node = Node(key,value) 
        self.insert(node) 
        self.cache[key] = node 

        if len(self.cache) > self.capacity: 
            lru = self.head.next 
            del self.cache[lru.key] 
            self.remove(lru) 
        
