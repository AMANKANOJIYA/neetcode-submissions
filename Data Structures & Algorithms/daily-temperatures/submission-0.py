class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if len(temperatures)<=0:
            return [0]
        valR = [0]*len(temperatures)
        stack = [[temperatures[0],0]]
        for i in range(1,len(temperatures)):
            while len(stack)>=1 and temperatures[i]>stack[-1][0]:
                val = stack.pop()
                valR[val[1]] = i - val[1]
            stack.append([temperatures[i],i])
        return valR

