class MinStack:

    def __init__(self):
        self.stack = [] 
        self.prefStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)  
        if not self.prefStack: 
            self.prefStack.append(val) 
        else: 
            self.prefStack.append(min(val,self.prefStack[-1])) 

    def pop(self) -> None:
        self.stack.pop() 
        self.prefStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.prefStack[-1] 
