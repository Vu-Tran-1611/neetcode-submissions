class Node: 
    def __init__(self,key = None,val = None,next = None,prev = None):  
        self.key = key
        self.val = val 
        self.next = next
        self.prev = prev 
 
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity  
        self.cache = {} # {key: Node}
        self.head = Node() 
        self.tail = Node() 
        self.head.next = self.tail 
        self.tail.prev = self.head  

    def insert(self,node):
        nextHead = self.head.next 
        node.next = nextHead 
        node.prev = self.head 
        self.head.next = node 
        nextHead.prev = node 

    def remove(self,node): 
        prevNode = node.prev 
        nextNode = node.next 
        prevNode.next = nextNode 
        nextNode.prev = prevNode 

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
            lru = self.tail.prev 
            del self.cache[lru.key]
            self.remove(lru) 

        
