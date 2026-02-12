import sys
sys.setrecursionlimit(10**6)  

def dfs(node, adj, subtree_size, visited):
    visited[node] = True
    size = 1  
    for neighbor in adj[node]:
        if not visited[neighbor]:
            size += dfs(neighbor, adj, subtree_size, visited)
    subtree_size[node] = size
    return size

def solve():
    input_data = sys.stdin.read().splitlines()
    N, R = map(int, input_data[0].split())  
    adj = [[] for _ in range(N+1)]  
    for i in range(1, N):
        u, v = map(int, input_data[i].split())
        adj[u].append(v)
        adj[v].append(u)
    subtree_size = [0] * (N + 1) 
    visited = [False] * (N + 1)   
    dfs(R, adj, subtree_size, visited)  
    Q = int(input_data[N]) 
    results = []
    for i in range(N+1, N+1+Q):
        X = int(input_data[i])
        results.append(str(subtree_size[X]))
    sys.stdout.write("\n".join(results) + "\n")

solve()