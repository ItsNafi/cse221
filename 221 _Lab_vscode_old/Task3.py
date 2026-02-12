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
        cd, u = heapq.heappop(pq)
        if cd > danger[u]:
            continue
        for v, w in graph[u]:
            nd=max(cd, w)
            if nd<danger[v]:
                danger[v]=nd
                heapq.heappush(pq,(nd, v))
    result=[]
    for i in range(1,N+1):
        if danger[i]==inf:
            result.append('-1')  
        else:
            result.append(str(danger[i]))
    print(' '.join(result))
solve(N, M)