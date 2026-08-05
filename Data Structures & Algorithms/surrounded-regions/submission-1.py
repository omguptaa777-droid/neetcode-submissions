class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])

        queue = deque()
        # visited = [[False]*n for _ in range(m)]

        for r in range(m):
            for c in range(n):
                if board[r][c] == 'O':
                    if r == m-1 or c == n-1 or r == 0 or c == 0:
                        queue.append((r,c))
                        # visited[r][c] = True
                    else:
                        board[r][c] = '#'
        
        while queue:
            r,c = queue.popleft()
            for dr,dc in [[0,1],[0,-1],[-1,0],[1,0]]:
                nr,nc = r+dr,c+dc
                if 0<nr<m and 0<nc<n and board[nr][nc] == '#':
                    board[nr][nc] = "O"
                    queue.append((nr,nc))
                    # visited[nr][nc] = True
        
        for r in range(m):
            for c in range(n):
                if board[r][c] == '#':
                    board[r][c] = 'X'

