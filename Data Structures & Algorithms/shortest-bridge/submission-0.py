from collections import deque
from typing import List

class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        n = len(grid)
        dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        island1 = deque()

        # 1. Find one cell of the first island, then BFS to collect all of it
        def find_first_island():
            for r in range(n):
                for c in range(n):
                    if grid[r][c] == 1:
                        grid[r][c] = -1
                        q = deque([(r, c)])
                        island1.append((r, c))
                        while q:
                            cr, cc = q.popleft()
                            for dr, dc in dirs:
                                nr, nc = cr + dr, cc + dc
                                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 1:
                                    grid[nr][nc] = -1
                                    q.append((nr, nc))
                                    island1.append((nr, nc))
                        return  # exits both loops immediately

        find_first_island()

        # 2. Multi-source BFS from all cells of island 1 until hitting island 2 (1)
        steps = 0
        while island1:
            for _ in range(len(island1)):
                r, c = island1.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n:
                        if grid[nr][nc] == 1:
                            return steps
                        if grid[nr][nc] == 0:
                            grid[nr][nc] = -1
                            island1.append((nr, nc))
            steps += 1

        return -1