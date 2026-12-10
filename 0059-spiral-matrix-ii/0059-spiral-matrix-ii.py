class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        ptr = (0,0)
        direction = [(0,1),(1,0),(0,-1),(-1,0)]
        d_ptr = 0
        res = [[0] * n for _ in range(n)]
        
        for i in range(1,(n**2)+1):
            y,x = ptr
            dy,dx = direction[d_ptr]
            ty,tx = y + dy , x + dx
            res[y][x] = i
            if 0 <= ty < n and 0 <= tx < n and res[ty][tx] == 0:
                ptr = (ty,tx)
            else:
                d_ptr = (d_ptr + 1) % 4
                dy,dx = direction[d_ptr]
                ptr = (y+dy,x+dx)
        
        return res
            
        