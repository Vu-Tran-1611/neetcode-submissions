class Node: 
    def __init__(self,key,val): 
        self.key = key  
        self.val = val 
        self.prev = self.next = None
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity 
        self.left = Node(0,0) 
        self.right = Node(0,0)  
        self.left.next,self.right.prev = self.right,self.left
        self.cache = {}

    def remove(self,node): 
        prev,nxt = node.prev,node.next
        prev.next,nxt.prev = nxt,prev
    
    def insert(self,node): 
        prev = self.right.prev 
        node.next,node.prev = self.right,prev 
        prev.next = self.right.prev = node

    def get(self, key: int) -> int:
        if key in self.cache: 
            self.remove(self.cache[key]) 
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache: 
            self.remove(self.cache[key])  
        self.cache[key] = Node(key,value)
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity: 
            lru = self.left.next 
            self.remove(lru)
            del self.cache[lru.key] 

        
