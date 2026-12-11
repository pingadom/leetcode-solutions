class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m,n = len(obstacleGrid), len(obstacleGrid[0])
        dp = [[0]*n for _ in range(0,m)]
        for y in range(0,m):
            if obstacleGrid[y][0] == 1:
                break
            dp[y][0] = 1
        for x in range(0,n):
            if obstacleGrid[0][x] == 1:
                break
            dp[0][x] = 1

        for j in range(1,m):
            for i in range(1,n):
                if obstacleGrid[j][i] == 1:
                    continue
                else:
                    dp[j][i] = dp[j-1][i] + dp[j][i-1]
        
        return dp[m-1][n-1]