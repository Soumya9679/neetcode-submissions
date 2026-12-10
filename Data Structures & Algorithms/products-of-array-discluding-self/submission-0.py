class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1] * len(nums)
        prod = 1
        for i in range(1, len(nums)):
            prod *= nums[i-1]
            pre[i] *= prod
        prod = 1
        for i in range(2, (len(nums)+1)):
            prod *= nums[-(i-1)]
            pre[-i] *= prod
        return pre