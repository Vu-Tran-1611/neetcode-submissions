class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList: 
            return 0
        
        wordList.append(beginWord) 
        adj = defaultdict(list) 

        for w in wordList: 
            for i in range(len(w)): 
                pattern = w[:i] + "#" + w[i+1:] 
                adj[pattern].append(w) 


        queue = deque([beginWord]) 
        visited = set([beginWord])
        res = 1 
        while queue:  
            for _ in range(len(queue)): 
                word = queue.popleft()   
                if word == endWord: 
                    return res 
                for i in range(len(word)): 
                    pattern = word[:i] + "#" + word[i+1:] 
                    for nei in adj[pattern]: 
                        if nei not in visited: 
                            queue.append(nei) 
                            visited.add(nei) 
            res += 1 
        
        return 0 
                
