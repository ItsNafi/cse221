import sys
def bfs(start, g, color):
    queue = [start] 
    color[start] = 0  
    count = [0, 0]  
    count[0] += 1 
    while queue:
        node = queue.pop(0) 
        current_color = color[node]
        for neighbor in g[node]:
            if color[neighbor] == -1: 
                color[neighbor] = 1 - current_color  
                count[color[neighbor]] += 1
                queue.append(neighbor)
            elif color[neighbor] == current_color:
                pass
    return max(count[0], count[1])
def find_maximum(N, M, tackles):
    g = {i: [] for i in range(1, N+1)}  
    color = [-1] * (N + 1)  
    for u, v in tackles:
        g[u].append(v)
        g[v].append(u)
    max_robots_or = 0
    for i in range(1, N + 1):
        if color[i] == -1: 
            max_robots_or += bfs(i, g, color) 
    return max_robots_or
input_data = sys.stdin.read().splitlines()
N, M = map(int, input_data[0].split())
tackles = [tuple(map(int, line.split())) for line in input_data[1:M+1]]
print(find_maximum(N, M, tackles))