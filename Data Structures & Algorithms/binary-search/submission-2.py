class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        mid = int((l+r)/2)
        while l<=r:
            print(l,r,mid)
            if nums[mid]==target:
                return mid
            if nums[mid]<target:
                l = mid+1
            else:
                r = mid-1
            mid = int((l+r)/2)
        return -1 
        