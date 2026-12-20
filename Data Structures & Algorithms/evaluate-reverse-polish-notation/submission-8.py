class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = [] 
        ope = {"+","-","*","/"}
        for c in tokens: 
            if c in ope: 
                res = 0 
                p2 = int(stack.pop())
                p1 = int(stack.pop()) 
                if c == "+": 
                    res = p1 + p2 
                elif c == "-": 
                    res = p1 - p2 
                elif c == "*": 
                    res = p1 * p2 
                else: res = int(p1 // p2)
                stack.append(str(res)) 
            else: stack.append(c) 
        
        return int(stack.pop())
