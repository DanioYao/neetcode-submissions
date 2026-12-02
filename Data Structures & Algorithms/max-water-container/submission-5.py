class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        height = min(heights[l], heights[r])
        width = r - l 
        best_area = height * width

        while l < r:
            if heights[l] < heights[r]:
                area = (min(heights[l], heights[r])) * (r - l)
                l += 1
            elif heights[r] < heights[l]:
                area = (min(heights[l], heights[r])) * (r - l)
                r -= 1
            else:
                area = (min(heights[l], heights[r])) * (r - l)
                l += 1
                r -= 1
            if area > best_area:
                best_area = area
            
        return best_area