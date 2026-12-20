class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        openParenth = {"(","{","["}
        closedParenth = {")","}","]"}

        for c in s: 
            if c in openParenth: 
                stack.append(c) 
            else: 
                top = stack[-1] 
                if (top =="{" and c == "}") or (top == "(" and c == ")") or (top == "[" and c == "]"): 
                    stack.pop() 
                else: return False 
        
        if len(stack) == 0: return True
        return False 