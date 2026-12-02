class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        x = {}
        for i in nums:
            if i in x:
                x[i]+=1
            else:
                x[i]=1
        x = dict(sorted(x.items(), key=lambda item: item[1]))
        ans = list(x.keys())
        return ans[len(ans)-k:len(ans)] 