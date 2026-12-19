class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(list) 

        for s in strs: 
            tmp = [0] * 26 
            for i in range(len(s)): 
                tmp[ ord(s[i]) - ord('a') ] += 1 
            
            mp[tuple(tmp)].append(s) 
        
        return list(mp.values())

