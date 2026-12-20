class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1: return False  
        stack = []
        for c in s: 
            if c == '(' or c == '[' or c == '{': 
                stack.append(c) 
            else: 
                op = stack.pop() 
                if c == ')': 
                    if op != '(': return False 
                elif c == ']': 
                    if op != '[': return False 
                else: 
                    if op != '{': return False 
        
        return True 