class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        l = 0
        r = 1
        init = 1
        x = set(s[l])
        while r<len(s):
            if s[r] in x:
                x.remove(s[l])
                l+=1
            else:
                x.add(s[r])
                r+=1
                init = max(init,r-l)
        return init

        