class Node:
    def __init__(self,next = None,prev = None, val = None,key = None): 
        self.next = next 
        self.prev = prev 
        self.val = val 
        self.key = key
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity 
        self.tail = Node() 
        self.head = Node() 
        self.mp = {} # key: Node
        self.head.next = self.tail 
        self.tail.prev = self.head

    def remove(self,node): 
        prev = node.prev 
        nxt = node.next 
        prev.next = nxt 
        nxt.prev = prev 

    def insert(self,node): 
        prev = self.tail.prev 
        node.prev = prev 
        node.next = self.tail 
        prev.next = node 
        self.tail.prev = node 

    def get(self, key: int) -> int:
        if key not in self.mp: 
            return -1 
        
        node = self.mp[key]
        self.remove(node) 
        self.insert(node)
        return node.val
        
    def put(self, key: int, value: int) -> None:
        if key in self.mp:   
            node = self.mp[key]
            self.remove(node)
        
        node = Node(val = value, key = key) 
        self.mp[key] = node 
        self.insert(node) 

        if len(self.mp) > self.capacity: 
            node = self.head.next 
            self.remove(node)
            del self.mp[node.key]
        

        
