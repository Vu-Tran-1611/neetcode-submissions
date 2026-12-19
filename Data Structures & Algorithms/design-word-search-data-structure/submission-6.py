class TrieNode: 
    def __init__(self): 
        self.children = {} 
        self.isEnd = False 

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root 
        for c in word: 
            if c not in curr.children: 
                curr.children[c] = TrieNode()
            curr = curr.children[c] 
        
        curr.isEnd = True 

    def search(self, word: str) -> bool:
        def backtrack(node,index):
            if index >= len(word): 
                return node.isEnd 
            
            char = word[index] 
            if char != '.': 
                if char not in node.children: return False 
                return backtrack(node.children[char],index+1) 

            else:
                for child in node.children.values(): 
                    if backtrack(child,index+1):
                        return True  
            
            return False 
        return backtrack(self.root,0)







