class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        row, col = len(grid), len(grid[0])

        visited = set()

        def dfs(r, c):
            q = collections.deque()
            visited.add((r, c))
            q.append((r, c))
            area = 0
            while q:
                cur_r, cur_c = q.pop()
                area += 1
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                for dr, dc in  directions:
                    r = cur_r + dr
                    c = cur_c + dc
                    if 0<=r<row and 0<=c<col and grid[r][c] == 1 and (r, c) not in visited:
                        q.append((r, c))
                        visited.add((r, c))

            return area

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1 and (r, c) not in visited:
                    cur_area = dfs(r, c)
                    visited.add((r, c))
                    res = max(cur_area, res)

        return res
