import sys
from collections import deque
def bfs(start, N, adj):
    visited = [-1] * (N + 1)  
    visited[start] = 0
    queue = deque([start])
    second_node = start
    max_route = 0
    
    while queue:
        node = queue.popleft()
        for i in adj[node]:
            if visited[i] == -1:  
                visited[i] = visited[node] + 1
                queue.append(i)
                if visited[i] > max_route:
                    max_route = visited[i]
                    second_node = i
    
    return second_node, max_route, visited

def solve():
    input = sys.stdin.read
    data = input().splitlines()
    
    N = int(data[0])  
    adj = [[] for j in range(N + 1)] 
    
    for i in range(1, N):
        u, v = map(int, data[i].split())
        adj[u].append(v)
        adj[v].append(u)
    
    node_A, _, _ = bfs(1, N, adj)
    node_B, diameter, _ = bfs(node_A, N, adj)
    print(diameter)
    print(node_A, node_B)
solve()