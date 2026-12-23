class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = [] 

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minStack:
            if self.minStack[-1] > val:
                self.minStack.append(val)
            else:
                self.minStack = [val] + self.minStack
        else:
            self.minStack.append(val)

    def pop(self) -> None:
        popped = self.stack.pop()
        self.minStack.remove(popped)

    def top(self) -> int:
       return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
