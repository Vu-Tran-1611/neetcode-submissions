class Solution:
    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for s in strs:
            encodedString = encodedString + str(len(s)) + "#" + s
        return encodedString
            
    def decode(self, s: str) -> List[str]:
        out = []
        string = []
        k = 0
        for i in range(0,len(s)):
            if s[i] == "#": 
                out.append(string)
                string = []   
            else:
                k = int(s[i]) 
                string.append(s[i+2:i+2+k])
                i+=k 
        return out 


