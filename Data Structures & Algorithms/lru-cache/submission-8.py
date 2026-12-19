class Node: 
    def __init__(self,key = None,value = None): 
        self.key = key 
        self.value = value 
        self.next = self.prev = None
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity  
        self.cache = {} 
        self.head = Node() 
        self.tail = Node() 
        self.head.next,self.tail.prev = self.tail,self.head 


    def remove(self,node): 
        prev,nxt = node.prev,node.next 
        prev.next = nxt 
        nxt.prev = prev 

    def insert(self,node):  
        prev = self.tail.prev 
        node.next = self.tail 
        self.tail.prev = node 
        node.prev = prev 
        prev.next = node
        
    def get(self, key: int) -> int:
        if key not in self.cache: return -1 
        node = self.cache[key] 
        self.remove(node) 
        self.insert(node) 
        return node.value 

    def put(self, key: int, value: int) -> None:  
        if key in self.cache: 
            node = self.cache[key] 
            self.remove(node)  

        newNode = Node(key,value) 
        self.cache[key] = newNode 
        self.insert(newNode)  

        if len(self.cache) > self.capacity: 
            lru = self.head.next 
            self.remove(lru) 
            del self.cache[lru.key]  




        
