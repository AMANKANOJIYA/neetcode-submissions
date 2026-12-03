class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        x = set()
        i = 0
        j = 1
        k = len(nums)-1
        nums = sorted(nums)
        while i<=len(nums)-3:
            
            while j<k:
                thr = nums[i] + nums[j] + nums[k]
                if thr > 0:
                    k-=1
                elif thr < 0:
                    j+=1
                else:
                    x.add(tuple([nums[i],nums[j],nums[k]]))
                    j+=1
            if nums[i]>=0:
                break
            
            i = i+1
            j = i+1
            k = len(nums)-1
        return list(x)