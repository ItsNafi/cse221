import sys
from collections import deque

def bfs(N, adj, S, D):
    if S == D:
        return 0, [S]
    dist = [-1] * (N + 1)
    parent = [-1] * (N + 1)
    queue = deque([S])
    dist[S] = 0   
    while queue:
        node = queue.popleft()
        for neighbor in sorted(adj[node]):
            if dist[neighbor] == -1:  
                dist[neighbor] = dist[node] + 1
                parent[neighbor] = node
                queue.append(neighbor)
                if neighbor == D:
                    return dist[D], parent
    return -1, parent  
def reconstruct_path(parent, D):
    path = []
    current = D
    while current != -1:
        path.append(current)
        current = parent[current]
    
    return path[::-1]  
def main():
    N, M, S, D = map(int, input().split())
    adj = [[] for _ in range(N + 1)]
    if M > 0:
        u_nodes = list(map(int, input().split()))
        v_nodes = list(map(int, input().split()))
        for i in range(M):
            u = u_nodes[i]
            v = v_nodes[i]
            adj[u].append(v)
            adj[v].append(u)
    if M == 0:
        if S == D:
            print(0)
            print(S)
        else:
            print(-1)
        return
    dist, parent = bfs(N, adj, S, D)
    
    if dist == -1:
        print(-1)
    else:
        print(dist)
        path = reconstruct_path(parent, D)
        print(" ".join(map(str, path)))


main()

