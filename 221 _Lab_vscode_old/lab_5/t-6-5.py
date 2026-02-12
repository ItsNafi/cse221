import sys
sys.setrecursionlimit(2 * 10**5 + 5)

def dfs(v, adj, visited, rec_stack):
    visited[v] = True
    rec_stack[v] = True
    for neighbor in adj[v]:
        if not visited[neighbor]:  
            if dfs(neighbor, adj, visited, rec_stack):
                return True
        elif rec_stack[neighbor]:  
            return True
    rec_stack[v] = False
    return False

def cycle():
    input = sys.stdin.read
    data = input().splitlines()
    
    N, M = map(int, data[0].split())  
    adj = [[] for _ in range(N + 1)]
    for i in range(1, M + 1):
        u, v = map(int, data[i].split())
        adj[u].append(v)
    visited = [False] * (N + 1)
    rec_stack = [False] * (N + 1)
    for node in range(1, N + 1):
        if not visited[node]:  
            if dfs(node, adj, visited, rec_stack):
                print("YES")
                return
    
    print("NO")
cycle()