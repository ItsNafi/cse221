import sys
from collections import deque
input = sys.stdin.read
def bfs(N, M, edges):
    graph = [[] for i in range(N + 1)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    visited = [False] * (N + 1)
    queue = deque([1])
    visited[1] = True
    result = []
    while queue:
        n = queue.popleft()
        result.append(n)    
        for i in sorted(graph[n]): 
            if not visited[i]:
                visited[i] = True
                queue.append(i)
    return result
def main():
    data = input().splitlines()
    N, M = map(int, data[0].split())
    edges = []
    for line in data[1:M + 1]:
        u, v = map(int, line.split())
        edges.append((u, v))
    result = bfs(N, M, edges)
    print(" ".join(map(str, result)))

if __name__ == "__main__":
    main()