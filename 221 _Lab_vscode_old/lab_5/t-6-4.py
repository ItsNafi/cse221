import sys
from collections import deque

def bfs(N, adj, start, target):
    dist = [-1] * (N + 1) 
    parent = [-1] * (N + 1)  
    queue = deque([start])
    dist[start] = 0
    
    while queue:
        node = queue.popleft()
        
        for neighbor in adj[node]:
            if dist[neighbor] == -1: 
                dist[neighbor] = dist[node] + 1
                parent[neighbor] = node
                queue.append(neighbor)
                if neighbor == target:
                    return dist, parent   
    return dist, parent 

def construct(parent, start, target):
    path = []
    current = target
    while current != -1:
        path.append(current)
        current = parent[current]
    return path[::-1]  

def xtr():
    N, M, S, D, K = map(int, input().split())
    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v = map(int, input().split())
        adj[u].append(v)
    dist_s_to_k, parent_s_to_k = bfs(N, adj, S, K)
    dist_k_to_d, parent_k_to_d = bfs(N, adj, K, D)
    if dist_s_to_k[K] == -1 or dist_k_to_d[D] == -1:
        print(-1)
    else:
        path_s_to_k = construct(parent_s_to_k, S, K)
        path_k_to_d = construct(parent_k_to_d, K, D)
        full_path = path_s_to_k[:-1] + path_k_to_d 
        print(len(full_path) - 1) 
        print(" ".join(map(str, full_path)))

xtr()