class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1: return False  
        stack = []
        for c in s: 
            if c == '(' or c == '[' or c == '{': 
                stack.append(c) 
            else: 
                if stack: 
                    op = stack.pop() 
                else: return False 
                if c == ')': 
                    if op != '(': return False 
                elif c == ']': 
                    if op != '[': return False 
                else: 
                    if op != '{': return False 
        
        if stack: return False  
        return True 