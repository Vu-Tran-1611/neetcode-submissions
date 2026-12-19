class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = defaultdict(list) 
        for x in strs: 
            a = [0] * 26 
            for char in range(len(x)): 
                a[ord(x[char])-ord("a")]+= 1 
            hmap[tuple(a)].append(x) 

        return list(hmap.values()) 


            