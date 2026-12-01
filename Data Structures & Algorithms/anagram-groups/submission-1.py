class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        x = {}
        for i in range(len(strs)):
            a = "".join(sorted(strs[i]))
            if a in x:
                x[a].append(strs[i])
            else:
                x[a] = [strs[i]]
        y = []
        for i in x.values():
            y.append(i)
        return y