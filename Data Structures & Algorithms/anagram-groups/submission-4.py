class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = defaultdict(list)
        for s in strs:
            t = [0] * 26 
            for c in s: 
                t[ord(c) - ord('a')] += 1 
            
            hmap[tuple(t)].append(s)
        
        return list(hmap.values())