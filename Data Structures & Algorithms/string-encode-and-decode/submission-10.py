class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr = ""
        for s in strs: 
            encodedStr += str(len(s)) + "#" + s 
        return encodedStr
    def decode(self, s: str) -> List[str]:
        i = 0  
        out = []
        while i < len(s): 
            j = i 
            while s[j] != "#": 
                j += 1 
            l = s[i:j]   
            i = j + 1 
            j = i + int(l)   
            out.append(s[i:j]) 
            i = j 
        
        return out 
        
        "5 # h e l l o 3 # a b c "
        "0 1 2 3 4 5 6 7"
        "    i         j"