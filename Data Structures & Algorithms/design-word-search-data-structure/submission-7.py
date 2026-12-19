class Node: 
    def __init__(self): 
        self.children = {} 
        self.isEnd = False

class WordDictionary:

    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        curr = self.root 
        for w in word: 
            if w not in curr.children: 
                curr.children[w] = Node()
            
            curr = curr.children[w] 
        curr.isEnd = True 

    def search(self, word: str) -> bool:
        
        def backtrack(node = self.root,index = 0): 
            if index >= len(word): 
                return node.isEnd 
            
            char = word[index] 
            if char == ".": 
                for child in node.children.values(): 
                    if backtrack(child,index + 1): 
                        return True 

            else: 
                if char not in node.children: return False 
                return backtrack(node.children[char],index + 1) 

            return False 

        return backtrack()
        
