class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)<2:
            return False
        x = []
        p = {')':'(','}':'{',']':'['}
        for i in s:
            if (i not in p.keys()) and (i not in p.values()):
                continue
            if i in p.values():
                x.append(i)
            else:
                if len(x)==0 or p[i] != x[-1]:
                    return False
                x.pop()
        if len(x)!=0:
            return False
        return True
                    
        