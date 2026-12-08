class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        max_height = 0
        ret = []

        for i, height in enumerate(reversed(heights)):
            if height > max_height:
                max_height = height
                ret.insert(0, len(heights) - i - 1)  # O(n) — shifts all existing elements right
        ret.sort()
        return ret