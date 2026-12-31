class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        mul = 1
        z_indx = []
        for i, num in enumerate(nums):
            if num == 0:
                z_indx.append(i)
            else:
                mul *= num
        if len(z_indx)>1:
            return [0 for i in range(len(nums))]
        if len(z_indx) == 1:
            return [mul if i in z_indx else 0 for i in range(len(nums))]
        res = []
        for i in range(len(nums)):
            if i in z_indx:
                res.append(mul)
            else:
                res.append(mul // nums[i])
        return res