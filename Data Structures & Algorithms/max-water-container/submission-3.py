class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_w = 0

        l = 0
        r = len(heights) - 1

        while l < r:
            w = min(heights[l], heights[r]) * (r - l)
            if w > max_w:
                max_w = w

            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        return max_w