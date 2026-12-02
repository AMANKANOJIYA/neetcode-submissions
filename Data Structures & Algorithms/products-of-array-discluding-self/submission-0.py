class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        x = []
        for i,ele in enumerate(nums):
            if i == 0 :
                x.append(1)
            else:
                x.append(nums[i-1]*x[i-1])
        y = []
        for i,ele in enumerate(nums[::-1]):
            if i == 0 :
                y.append(1)
            else:
                y.append(nums[len(nums)-i]*y[i-1])
        return [x * y for x, y in zip(x, y[::-1])]