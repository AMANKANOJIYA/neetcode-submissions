class MinStack:

    def __init__(self):
        self.stack = []
        self.minv = float('inf')

    def push(self, val: int) -> None:
        self.minv = min(self.minv,val)
        self.stack.append(val)

    def pop(self) -> None:
        x = self.stack.pop()
        if x==self.minv:
            self.minv = float('inf')
            for i in self.stack:
                self.minv = min(self.minv,i)

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minv
