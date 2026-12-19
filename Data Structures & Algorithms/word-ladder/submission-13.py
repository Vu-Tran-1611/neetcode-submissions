class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList: return 0 
        adj = defaultdict(set) 
        wordList.append(beginWord) 

        for w in wordList: 
            for i in range(len(w)): 
                pattern = w[:i] + "*" + w[i+1:]
                adj[pattern].add(w) 
        
        queue = deque([beginWord]) 
        seen = set([beginWord]) 

        cnt = 1
        while queue: 
            for i in range(len(queue)): 
                word = queue.popleft()   
                if word == endWord: return cnt 
                for i in range(len(word)):   
                    pattern = word[:i] + "*" + word[i+1:] 
                    for nei in adj[pattern]: 
                        if nei not in seen: 
                            queue.append(nei) 
                            seen.add(nei) 

            cnt += 1
        return 0 