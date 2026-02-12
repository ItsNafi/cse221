import heapq
import sys
def dijkstra(N, adj, source):
    dist = [float('inf')] * (N + 1)
    dist[source] = 0
    pq = [(0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        
        if d > dist[u]:
            continue
        for v, weight in adj[u]:
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))
    return dist
def second_shortest_path(N, adj, S, D):
    dist_from_S = dijkstra(N, adj, S)
    if dist_from_S[D] == float('inf'):
        return -1
    shortest_path = dist_from_S[D]
    second_shortest = float('inf')
    for u in range(1, N + 1):
        for v, weight in adj[u]:
            modified_adj = [[] for _ in range(N + 1)]
            for i in range(1, N + 1):
                for j, w in adj[i]:
                    if not (i == u and j == v):  
                        modified_adj[i].append((j, w))
            dist_from_S_modified = dijkstra(N, modified_adj, S)
            if dist_from_S_modified[D] > shortest_path:
                second_shortest = min(second_shortest, dist_from_S_modified[D])
    if second_shortest == float('inf'):
        return -1
    return second_shortest
def solve():
    N, M, S, D = map(int, input().split())
    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        u, v, w = map(int, input().split())
        adj[u].append((v, w))
        adj[v].append((u, w))  
    result = second_shortest_path(N, adj, S, D)
    print(result)
solve()