class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        row,col = len(grid), len(grid[0])
        visited = set()
        count = 0

        def bfs(r, c):
            q = collections.deque()
            visited.add((r, c))
            q.append((r, c))

            while q:
                cur_r, cur_c = q.popleft()
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

                for dr, dc in directions:
                    r = cur_r + dr
                    c = cur_c + dc
                    if 0<=r<row and 0<=c<col and grid[r][c] == '1' and (r, c) not in visited:
                        q.append((r, c))
                        visited.add((r, c))
            
        for r in range(row):
            for c in range(col):
                if grid[r][c] == '1' and ((r,c)) not in visited:
                    bfs(r, c)
                    count += 1
        return count
