class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        for num in nums:
            if num != 0:
                prod = prod * num
        if nums.count(0) > 1:
            return [0] * len(nums)

        if 0 in nums:
            return [prod if num == 0 else 0 for num in nums]

        return [prod // num for num in nums]
            
        