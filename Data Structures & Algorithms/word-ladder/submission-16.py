class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList: 
            return 0 
        
        wordList.append(beginWord)
        adj = defaultdict(list) 

        for word in wordList: 
            for j in range(len(word)): 
                pattern = word[:j] + "#" + word[j+1:] 
                adj[pattern].append(word) 
        # Time: O(n*m *m ) => O(n*m^2), n: # words, m: # characters 
        # Space: O(n * m^2)
        # {
        # "*at" : cat,bat 
        # "c*t" : cat, 
        #}  

        visited = set([beginWord]) 
        queue = deque([ beginWord ]) 
        res = 1

        while queue: 
            # length = len(queue)
            for i in range(len(queue)): 
                node = queue.popleft() 
                if node == endWord: 
                    return res 
                for j in range(len(node)): 
                    pattern = node[:j] + "#" + node[j+1:] 
                    for nei in adj[pattern]: 
                        if nei not in visited: 
                            queue.append(nei) 
                            visited.add(nei) 

            res += 1 
        return 0 

