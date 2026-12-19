class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr = "" 
        for s in strs: 
            encodedStr += str(len(s)) + "#" + s 
        
        return encodedStr
    def decode(self, s: str) -> List[str]:
        out = [] 
        i = 0 

        while i < len(s): 
            j = i 
            while s[j] != "#" : 
                j += 1
            l = s[i:j] 
            i = j + 1 
            j = i + int(l) 
            out.append(s[i : j]) 
            i = j 
        
        return out 