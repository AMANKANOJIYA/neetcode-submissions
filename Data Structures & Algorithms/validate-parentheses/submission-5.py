class Solution:
    def isValid(self, s: str) -> bool:
        x = []
        p = {')':'(','}':'{',']':'['}
        for i in s:
            if i in p.values():
                x.append(i)
            else:
                if len(x)==0 or p[i] != x[-1]:
                    return False
                x.pop()
        return True if not x else False
                    
        