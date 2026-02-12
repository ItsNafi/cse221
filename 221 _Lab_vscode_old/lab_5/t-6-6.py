import sys
from collections import deque
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def bfs(grid, visited, r, h, R, H):
    queue = deque([(r, h)])
    visited[r][h] = True
    diamonds_collected = 0
    
    while queue:
        r, h = queue.popleft()
        if grid[r][h] == 'D':
            diamonds_collected += 1
        for i, j in directions:
            nr, nh = r + i, h + j
            if 0 <= nr < R and 0 <= nh < H and not visited[nr][nh] and grid[nr][nh] != '#':
                visited[nr][nh] = True
                queue.append((nr, nh))
    
    return diamonds_collected

def main():
    input = sys.stdin.read
    data = input().splitlines()
    R, H = map(int, data[0].split())
    grid = [list(data[i + 1]) for i in range(R)]
    
    visited = [[False] * H for _ in range(R)]
    max_d = 0
    
    for r in range(R):
        for h in range(H):
            if grid[r][h] != '#' and not visited[r][h]:
                max_d = max(max_d, bfs(grid, visited, r, h, R, H))
    
    print(max_d)
check = True  

if check:
    main()