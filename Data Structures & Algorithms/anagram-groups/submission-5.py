class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(List)

        for s in strs: 
            t = [0] * 26 
            for c in s: 
                t[ord(c) - ord('a')] += 1 
            
            mp[ tuple(t) ].append(s)  
        
        return mp.values()