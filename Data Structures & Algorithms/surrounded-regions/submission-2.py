class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])

        visited = [[False]*n for _ in range(m)]

        def dfs(r,c):
            board[r][c] = '#'
            visited[r][c] = True
            for dr,dc in [[-1,0],[1,0],[0,1],[0,-1]]:
                nr,nc = r+dr,c+dc
                if 0<=nr<m and 0<=nc<n and not visited[nr][nc] and board[nr][nc] == 'O':
                    dfs(nr,nc)

        for r in [0,m-1]:
            for c in range(n):
                if board[r][c] == 'O':
                    dfs(r,c)
        for c in [0,n-1]:
            for r in range(m):
                if board[r][c] == 'O':
                    dfs(r,c)
        
        for r in range(m):
            for c in range(n):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == '#':
                    board[r][c] = 'O'
        
