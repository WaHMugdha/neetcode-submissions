class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        row, col = len(grid), len(grid[0])
        count = 0

        q = collections.deque()
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c]:
                    count += 1

        if count == 0:
            return 0
        
        mins = 0
                    
        while q and count > 0:
            for _ in  range(len(q)):
                cur_r, cur_c = q.popleft()
                dir = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                for dr, dc in dir:
                    r = cur_r + dr
                    c = cur_c + dc
                    if 0<=r<row and 0<=c<col and grid[r][c] == 1:
                        grid[r][c] = 2
                        q.append((r, c))
                        count -= 1
            mins += 1
                            
        return mins if count == 0 else -1