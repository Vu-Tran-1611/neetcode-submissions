class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = defaultdict(list)

        for s in strs: 
            temp = [0] * 26 
            for c in s: 
                temp[ord(c)-ord('a')] += 1 
            
            hmap[tuple(temp)].append(s) 
        
        out = [] 
        
        for k,v in hmap.items(): 
            out.append(v) 
        
        return out