class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if len(temperatures)<=0:
            return [0]
        stack = [[temperatures[0],0]]
        for i in range(1,len(temperatures)):
            while len(stack)>=1 and temperatures[i]>stack[-1][0]:
                val = stack.pop()
                temperatures[val[1]] = i - val[1]
            stack.append([temperatures[i],i])
        for i in stack:
            temperatures[i[1]] = 0
        return temperatures

