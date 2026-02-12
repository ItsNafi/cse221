import sys
import heapq
N, M = map(int, sys.stdin.readline().split())
def solve(N, M):
    graph = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v, w = map(int, sys.stdin.readline().split())
        graph[u].append((v, w))
        graph[v].append((u, w)) 
    inf = float('inf')
    danger = [inf] * (N + 1)
    danger[1] = 0 
    pq = [(0, 1)] 
    while pq:
        curr_danger, u = heapq.heappop(pq)
        if curr_danger > danger[u]:
            continue
        for v, w in graph[u]:
            new_danger = max(curr_danger, w)
            if new_danger < danger[v]:
                danger[v] = new_danger
                heapq.heappush(pq, (new_danger, v))
    result = []
    for i in range(1, N + 1):
        if danger[i] == inf:
            result.append('-1')  
        else:
            result.append(str(danger[i]))
    print(' '.join(result))
solve(N, M)