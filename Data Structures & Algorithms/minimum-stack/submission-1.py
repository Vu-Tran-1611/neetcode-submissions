class MinStack:
    def __init__(self):
        self.stack = [] 
        self.minV = float("inf")
        self.temp = []

    def push(self, val: int) -> None:
        self.stack.append(val) 
        self.minV = min(self.minV,val)
        self.temp.append(self.minV)

    def pop(self) -> None:
        self.stack.pop() 
        self.temp.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.temp[-1]
