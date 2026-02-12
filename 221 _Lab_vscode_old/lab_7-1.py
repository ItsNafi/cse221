import sys
import heapq
data = sys.stdin.read().splitlines()
N, M, S, D = map(int, data[0].split())
u = list(map(int, data[1].split()))
v = list(map(int, data[2].split()))
w = list(map(int, data[3].split()))
def dijkstra(N, M, S, D, u, v, w):
    adj = [[] for _ in range(N+1)]
    for i in range(M):
        adj[u[i]].append((v[i], w[i])) 
    distance = [float('inf')] * (N + 1)
    parent = [None] * (N + 1)
    distance[S] = 0
    pq = []
    heapq.heappush(pq, (0, S)) 
    while pq:
        dist_u, u_node = heapq.heappop(pq)
        if dist_u > distance[u_node]:
            continue
        for v_node, weight in adj[u_node]:
            if distance[v_node] > dist_u + weight:
                distance[v_node] = dist_u + weight
                parent[v_node] = u_node
                heapq.heappush(pq, (distance[v_node], v_node))
    if distance[D] == float('inf'):
        print(-1)
        return
    path = []
    current = D
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse() 
    print(distance[D])
    print(' '.join(map(str, path)))
dijkstra(N, M, S, D, u, v, w)