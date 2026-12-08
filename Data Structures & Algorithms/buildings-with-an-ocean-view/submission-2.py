class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        max_height = 0
        ret = []

        for i, height in enumerate(reversed(heights)):
            if height > max_height:
                max_height = height
                ret.append(len(heights) - i - 1)
        ret.reverse()
        return ret