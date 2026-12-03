class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        x = {}
        for i in s1:
            if i in x:
                x[i]+=1
            else:
                x[i] = 1
        r = len(s1)-1
        for l in range(len(s2)-r):
            print(l,r)
            y = {}
            for i in range(l,r+1):
                if s2[i] in y:
                    y[s2[i]]+=1
                else:
                    y[s2[i]] = 1
            print(x,y)
            if y==x:
                return True
            r+=1
        return False

