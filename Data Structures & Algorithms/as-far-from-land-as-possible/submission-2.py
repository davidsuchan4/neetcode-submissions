from collections import deque
from typing import List


class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:
        r_size = len(grid)
        c_size = len(grid[0])

        q = deque()

        for r in range(r_size):
            for c in range(c_size):
                if grid[r][c] == 1:
                    q.append((r, c))
                    grid[r][c] = -1

        dirs = [
            [1, 0], [0, 1], [-1, 0], [0, -1]
        ]
        r = 0
        c = 0

        while q:
            r, c = q.popleft()
            for i in range(4):
                new_r = r + dirs[i][0]
                new_c = c + dirs[i][1]
                if new_r >= 0 and new_r < r_size and new_c >= 0 and new_c < c_size:
                    if grid[new_r][new_c] != -1:
                        if grid[new_r][new_c] > 0:
                            continue
                        else:
                            if grid[r][c] == -1:
                                grid[new_r][new_c] = 1
                                q.append((new_r, new_c))
                            else:
                                grid[new_r][new_c] = grid[r][c] + 1
                                q.append((new_r, new_c))

        return grid[r][c] if grid[r][c] > 0 else -1

        return -1