class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = [] 
        operates = {"+","-","*","/"} 

        for t in tokens: 
            if t not in operates: stack.append(t) 
            else: 
                n2 = stack.pop() 
                n1 = stack.pop() 
                res = 0 
                if t == "+": 
                    res = int(n1) + int(n2) 
                elif t == "-": 
                    res = int(n1) - int(n2) 
                elif t == "*":
                    res = int(n1) * int(n2) 
                else: 
                    res = int(int(n1) / int(n2)) 
                stack.append(res) 
        
        return int(stack.pop())
