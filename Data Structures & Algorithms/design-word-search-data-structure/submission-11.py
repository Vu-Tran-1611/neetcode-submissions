class Node: 
    def __init__(self): 
        self.children = {} 
        self.isEnd = False 
class WordDictionary:

    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        curr = self.root 
        for c in word: 
            if c not in curr.children: 
                curr.children[c] = Node() 
            curr = curr.children[c] 
        curr.isEnd = True 

    def search(self, word: str) -> bool:
        def dfs(curr,index): 
            if index >= len(word): 
                return curr.isEnd  
            
            char = word[index] 
            if char == ".": 
                for node in curr.children.values(): 
                    if dfs(node,index+1): 
                        return True 
            else: 
                if char in curr.children: 
                    return dfs(curr.children[char],index + 1)
            return False 

        return dfs(self.root,0)
    
