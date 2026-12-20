class Solution:

    def encode(self, strs: List[str]) -> str: 
        encodedStr = ""
        for s in strs: 
            encodedStr += str(len(s)) + "#" + s
        return encodedStr 
    def decode(self, s: str) -> List[str]:
        out = []
        i = 0 
        j = i + 1 
        while j < len(s):  
            strLen = s[i:j] 
            i = j + 1  

            j = i + int(strLen)  
        
            out.append(s[i:j])  
            i = j 
            j +=1 
        
        return out 
