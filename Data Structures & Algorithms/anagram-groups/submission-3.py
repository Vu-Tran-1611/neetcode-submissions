class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = defaultdict(list)

        for n in strs: 
            a = [0] * 26 

            for c in n: 
                a[ ord(c) - ord('a') ] += 1 
            
            hmap[ tuple(a) ].append(n) 
        
        return list(hmap.values())