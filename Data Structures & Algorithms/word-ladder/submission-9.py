class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList: 
            return 0 
        
        wordList.append(beginWord)
        adj = defaultdict(list)  
        
        for w in wordList: 
            for i in range(len(w)): 
                pattern = w[:i] + "*" + w[i+1:] 
                adj[pattern].append(w) 
        
        cnt = 1 
        queue = deque([beginWord])  
        seen = set([beginWord])

        while queue:            
            length = len(queue)  
            for _ in range(length): 
                word = queue.popleft()  
                if word == endWord: 
                    return cnt  
                for i in range(len(word)): 
                    pattern = word[:i] + "*" + word[i+1:] 
                    for nei in adj[pattern]: 
                        if nei not in seen: 
                            seen.add(nei) 
                            queue.append(nei) 
            cnt += 1 

        return cnt 

        
        