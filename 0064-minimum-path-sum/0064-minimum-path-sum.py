class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        dp = [[0]*m for _ in range(n)]

        c = 0
        for x in range(m):
            c += grid[0][x]
            dp[0][x] = c
        c = 0
        for y in range(n):
            c += grid[y][0]
            dp[y][0] = c

        for j in range(1,n):
            for i in range(1,m):
                dp[j][i] = grid[j][i] + min(dp[j-1][i],dp[j][i-1])
        
        return dp[-1][-1]
        
            
        