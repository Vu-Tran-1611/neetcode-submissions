class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList: return 0 
        wordList.append(beginWord) 
        adj = defaultdict(set) 
        for w in wordList: 
            for i in range(len(w)): 
                pattern = w[:i] + "*" + w[i+1:] 
                adj[pattern].add(w) 
        
        cnt = 1 
        queue = deque([beginWord]) 
        seen = set([beginWord]) 
        
        while queue: 
            for i in range(len(queue)): 
                w = queue.popleft() 
                if w == endWord: return cnt 
                for i in range(len(w)): 
                    pattern = w[:i] + "*" + w[i+1:]
                    for nei in adj[pattern]: 
                        if nei not in seen: 
                            seen.add(nei) 
                            queue.append(nei)
            cnt += 1
        
        return 0 
