class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        fresh = 0
        minutes = 0
        queue = deque()

        for r in range(n):
            for c in range(m):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    queue.append((r,c))

       
        while fresh > 0 and queue:
            for _ in range(len(queue)):
                row,col = queue.popleft()
                for dr,dc in [[0,1],[0,-1],[-1,0],[1,0]]:
                    nr,nc = row+dr,col+dc
                    if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 1:
                        fresh -= 1
                        grid[nr][nc] = 2
                        queue.append((nr,nc))
                
            minutes += 1

        
        return minutes if fresh == 0 else -1