class Solution:
    def isValid(self, s: str) -> bool:
        if not s: return True 
        stack = []  
        closed = {")","]","}"}  
        matchings = {")":"(", "}":"{", "]":"["}
        for c in s: 
            if c in closed: 
                if stack: 
                    t = stack.pop()   
                    if matchings[c] != t: return False 
                else: return False 
            else: 
                stack.append(c)
    

        return not stack 