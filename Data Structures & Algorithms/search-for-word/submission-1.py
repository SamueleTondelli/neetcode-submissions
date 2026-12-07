class Solution:
    def dfs(self, board: List[List[str]], word: str, visited: List[List[bool]], i: int, j: int, k: int) -> bool:
        if visited[i][j] or word[k] != board[i][j]:
            return False
        
        if k == len(word) - 1:
            return True
        
        visited[i][j] = True
        ret = False
        if i > 0:
            ret = ret or self.dfs(board, word, visited, i-1, j, k+1)
        if i < len(board)-1:
            ret = ret or self.dfs(board, word, visited, i+1, j, k+1)
        if j > 0:
            ret = ret or self.dfs(board, word, visited, i, j-1, k+1)
        if j < len(board[0])-1:
            ret = ret or self.dfs(board, word, visited, i, j+1, k+1)
        visited[i][j] = False
        return ret

    def exist(self, board: List[List[str]], word: str) -> bool:
        n = len(board)
        m = len(board[0])
        for i, row in enumerate(board):
            for j, c in enumerate(row):
                if c == word[0]:
                    visited = [[False for _ in range(m)] for _ in range(n)]
                    if self.dfs(board, word, visited, i, j, 0):
                        return True
        return False