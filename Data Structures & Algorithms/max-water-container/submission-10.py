class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        n, size = len(heights), len(heights)
        areas = []
        for i in range(0, n):
            #[1,7,2,5,12,3,500,500,7,8,4,7,3,6]
            height = min(heights[l], heights[r])
            width = size - 1
            heapq.heappush_max(areas, (height * width))
            if heights[l] == height:
                l += 1
                size -= 1
            if heights[r] == height:
                r -= 1
                size -= 1
            if l == r:
                break
        ans = areas[0]
        return ans

            

