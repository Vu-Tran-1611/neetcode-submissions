class Solution:
    def isValid(self, s: str) -> bool:
        stack = []  
        closed = {")","]","}"}  
        matchings = {")":"(", "}":"{", "]":"["}
        for c in s: 
            if c in closed: 
                t = stack.pop()  
                if matchings[c] != t: return False 
            else: 
                stack.append(c)
    

        return not stack 