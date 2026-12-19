class Solution:

    def encode(self, strs: List[str]) -> str:
        e = "" 
        for s in strs: 
            e +=  str(len(s)) + "#" +  s  
        return e

    def decode(self, s: str) -> List[str]:
        # 5 # H e l l o 5 # W  o  r  l  d 
        # 0 1 2 3 4 5 6 7 8 9  10 11 12 13 
        # 
        #               l 
        #               r 
        out = [] 
        l = 0 
        while l < len(s):
            r = l 
            while s[r] != "#": 
                r += 1 
            leng = int(s[l:r])
            l = r + 1 
            r = l + leng
            out.append(s[l:r]) 
            l = r 

        return out 
