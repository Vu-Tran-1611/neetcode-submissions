class Node: 
    def __init__(self,key = -1,val = 0,next = None,prev = None): 
        self.key = key
        self.val = val 
        self.next = next 
        self.prev = prev 

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity  
        self.cache = {}
        self.head = Node() 
        self.tail = Node() 
        self.head.next = self.tail 
        self.tail.prev = self.head 

    def insert(self,node): 
        prev = self.tail.prev 
        prev.next = node
        self.tail.prev = node 
        node.prev = prev 
        node.next = self.tail 
    
    def remove(self,node):  
        prev,nxt = node.prev,node.next 
        prev.next = nxt 
        nxt.prev = prev 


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
        self.cache[key] = node   
        self.insert(node) 
        if len(self.cache) > self.capacity: 
            lru = self.head.next 
            del self.cache[lru.key] 
            self.remove(lru) 

