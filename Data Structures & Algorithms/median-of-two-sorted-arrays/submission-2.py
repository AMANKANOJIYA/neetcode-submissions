class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        num = nums1+nums2
        num = sorted(num)
        x = (len(num)-1)//2
        if len(num)%2==0:
            return (num[x]+num[x+1])/2
        else:
            return num[x]
