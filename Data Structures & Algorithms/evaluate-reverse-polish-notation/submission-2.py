class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operator = ['+','-','*','/']
        for i in tokens:
            if i not in operator:
                stack.append(int(i))
            else:
                val2 = stack.pop()
                val1 = stack.pop()
                sol = 0
                if i == '+':
                    sol = val1+val2
                elif i == '-':
                    sol = val1-val2
                elif i == '*':
                    sol = val1*val2
                elif i == '/':
                    sol = int(val1/val2)
                stack.append(sol)
        return int(stack[0])