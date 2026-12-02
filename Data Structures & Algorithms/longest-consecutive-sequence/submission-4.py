class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        nums = sorted(nums)
        longest = 1
        cur_lon = 1
        for i in range(1,len(nums)):
            val = nums[i]-nums[i-1]
            if val == 1:
                cur_lon+=1
            if val>1:
                cur_lon = 1
            if cur_lon>longest:
                longest = cur_lon
        return longest