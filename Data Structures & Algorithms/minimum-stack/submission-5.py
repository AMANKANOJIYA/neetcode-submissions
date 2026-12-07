class MinStack:

    def __init__(self):
        self.stack = []
        self.minv = float('inf')

    def push(self, val: int) -> None:
        val = [val,self.minv]
        self.minv = min(self.minv,val[0])
        self.stack.append(val)

    def pop(self) -> None:
        x = self.stack.pop()
        self.minv = x[1]

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.minv
