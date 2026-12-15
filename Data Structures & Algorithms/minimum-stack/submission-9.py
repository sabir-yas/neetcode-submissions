class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []

    def push(self, val: int) -> None:
        #want to check the minimum of current stack top and current minstack top
        self.stack.append(val)

        if self.minstack:
            prev = self.minstack[-1]
            self.minstack.append(min(prev, val))
        else:
            self.minstack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
        
