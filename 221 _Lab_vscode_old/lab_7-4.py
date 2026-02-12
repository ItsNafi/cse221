import sys
import heapq
data_1 = sys.stdin.read().splitlines()
N, M, S, D = map(int, data_1[0].split())
def Beautiful_path(data_1,N, M, S, D):
    weights = list(map(int, data_1[1].split()))  
    weights = [0] + weights  
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 + M):
        u, v = map(int, data_1[i].split())  
        graph[u].append(v)
    inf = float('inf')
    distance = [inf] * (N + 1)  
    parent = [None] * (N + 1)  
    visited = [False] * (N + 1) 
    distance[S] = weights[S]
    pq = [(weights[S], S)]  
    while pq:
        current_cost, u = heapq.heappop(pq)
        if u == D:
            print(current_cost)
            return
        if visited[u]:
            continue
        visited[u] = True
        for v in graph[u]:
            new_cost = current_cost + weights[v]
            if new_cost < distance[v]:
                distance[v] = new_cost
                parent[v] = u
                heapq.heappush(pq, (new_cost, v))
    if distance[D] == inf:
        print(-1)
Beautiful_path(data_1,N, M, S, D)