class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # max_capacity = 0
        # for i in range(len(heights)):
        #     for j in range(len(heights)):
        #         if i != j:
        #             max_capacity = max(max_capacity, abs(i-j)*min(heights[i], heights[j]))


        l = 0
        r = len(heights) - 1
        max_area = 0
        while l <= r:
            max_area = max(min((heights[l], heights[r]))*(r - l), max_area)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return max_area
        