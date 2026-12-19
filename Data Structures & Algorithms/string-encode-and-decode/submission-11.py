class Solution:

    def encode(self, strs: List[str]) -> str: 
        out = ""
        for s in strs: 
            out += str(len(s))  + "#"  + s 
        return out
    def decode(self, s: str) -> List[str]:
        out = [] 
        l = 0
        r = 1 
        # 5 # h e l l o 5 # w o r l d  
        # 0 1 2 3 4 5 6 7 8 9 1 1 2 
        #     l         r 
        while l < len(s):  
            while s[r] != '#': 
                r += 1 

            strLen = int(s[l:r])
            l = r + 1 
            r = l + strLen 
            out.append(s[l:r]) 
            l = r 
            r = l + 1 
        return out 


