class Solution:
    def check(self, nums: List[int]) -> bool:
        decrease = 0

        for i in range(len(nums)):
            if nums[i] > nums[(i + 1) % len(nums)]:
                decrease += 1
        
        return decrease <= 1