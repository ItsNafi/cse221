import sys
sys.setrecursionlimit(2 * 100000 + 5)

def dfs(node, adj, visited, result):
    visited[node] = True
    result.append(node)
    for neighbor in adj[node]:
        if not visited[neighbor]:
            dfs(neighbor, adj, visited, result)

def root():
    N, M = map(int, input().split())
    adj = [[] for _ in range(N + 1)]
    u_nodes = list(map(int, input().split()))
    v_nodes = list(map(int, input().split()))
    for i in range(M):
        u = u_nodes[i]
        v = v_nodes[i]
        adj[u].append(v)
        adj[v].append(u)
    for i in range(1, N + 1):
        adj[i].sort()
    visited = [False] * (N + 1)
    result = []
    dfs(1, adj, visited, result)
    print(" ".join(map(str, result)))

if __name__ == "__main__":
 root()