class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        has = defaultdict(list)
        for i in strs:
            x = [0]*26
            for a in i:
                x[ord(a)-ord("a")] += 1
            has[tuple(x)].append(i)
        return list(has.values())