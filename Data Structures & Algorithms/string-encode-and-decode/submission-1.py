class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = "" 
        for s in strs:
            encodedString+=str(len(s)) + "#" + s 
        return encodedString
    def decode(self, s: str) -> List[str]:
        out = [] 
        i = 0 
        while i < len(s): 
            j=i 
            while s[j] != '#': 
                j+=1 
            l = int( s[i:j] )
            i = j + 1 
            j = i + l
            out.append(s[i:j]) 
            i = j
        return out 

       # ---  4#abcd5#bcdd