class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = collections.deque()
        m = len(grid)
        n = len(grid[0])
        n_fresh = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    n_fresh += 1
        mins = 0
        while len(q) > 0 and n_fresh > 0:
            mins += 1
            n_rotten = len(q)
            for _ in range(n_rotten):
                i, j = q.popleft()
                for d in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
                    di = i + d[0]
                    dj = j + d[1]
                    if di in range(m) and dj in range(n) and grid[di][dj] == 1:
                        grid[di][dj] = 2
                        q.append((di, dj))
                        n_fresh -= 1          
        
        return mins if n_fresh == 0 else -1