import sys
from collections import deque
def bfs(N, x1, y1, x2, y2):
    directions = [(2, 1), (2, -1), (-2, 1), (-2, -1),
                  (1, 2), (1, -2), (-1, 2), (-1, -2)]
    queue = deque([(x1, y1, 0)])  
    visited = [[False] * N for _ in range(N)] 
    visited[x1-1][y1-1] = True  
    while queue:
        x, y, dist = queue.popleft() 
        if (x, y) == (x2, y2):
            return dist
        for A, B in directions:
            nn, nm = x + A, y + B
            if 1 <= nn <= N and 1 <= nm <= N and not visited[nn-1][nm-1]:
                visited[nn-1][nm-1] = True
                queue.append((nn, nm, dist + 1))  
    
    return -1 
input_data = sys.stdin.read().splitlines()
N = int(input_data[0])
x1, y1, x2, y2 = map(int, input_data[1].split()) 

print(bfs(N, x1, y1, x2, y2))
