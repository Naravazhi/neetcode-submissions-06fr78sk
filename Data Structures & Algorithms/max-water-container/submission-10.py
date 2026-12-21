class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxArea = float("-inf")

        while left < right:
            height = min(heights[left], heights[right])
            width = right - left 
            currArea = width * height
            maxArea = max(maxArea, currArea)
            if heights[left] >= heights[right]:
                right -= 1
            else:
                left += 1
        return maxArea
     


























        # left = 0
        # right = len(heights) - 1

        # max_area = float("-inf")

        # while left < right:
        #     width = right - left
        #     height = min(heights[left], heights[right])
        #     max_area = max(max_area, width * height)
        #     if heights[left] <= heights[right]:
        #         left += 1
        #     else:
        #         right -= 1
        # return max_area
