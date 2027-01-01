class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res: list[int] = []
        mul = 1
        for i in range(len(nums)):
            res.append(mul)
            mul*=nums[i]

        mul = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] = mul * res[i]
            mul *= nums[i]
        return res