class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1: 
            return False 
        
        stack = [] 

        for c in s: 
            if c == "(" or c == "[" or c == "{": 
                stack.append(c) 
            else: 
                if not stack: 
                    return False  
                
                op = stack.pop() 
                if c== ")" and op != "(" : return False
                elif c== "}" and op != "{" : return False
                elif c == "]" and op != "[" : return False 
        
        if stack: return False 
        return True 