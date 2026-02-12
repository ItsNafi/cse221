import sys
import heapq
data =sys.stdin.read().splitlines()
N, M, S, T = map(int, data[0].split())
def dijkstra(N, graph, start):
    dist = [float('inf')] * (N + 1)
    dist[start] = 0
    pq = [(0, start)]  
    while pq:
        current_dist, node = heapq.heappop(pq)
        if current_dist > dist[node]:
            continue
        for neighbor, weight in graph[node]:
            new_dist = current_dist + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))
    return dist
def solve(N, M, S, T):
    graph = [[] for _ in range(N + 1)]
    for i in range(1, M + 1):
        u, v, w = map(int, data[i].split())
        graph[u].append((v, w))
    alice_dist = dijkstra(N, graph, S)
    bob_dist = dijkstra(N, graph, T)
    min_time = float('inf')
    meeting_node = -1
    for i in range(1, N + 1):
        if alice_dist[i] != float('inf') and bob_dist[i] != float('inf'):
            max_time = max(alice_dist[i], bob_dist[i])
            if max_time < min_time:
                min_time = max_time
                meeting_node = i
            elif max_time == min_time and i < meeting_node:
                meeting_node = i
    if meeting_node == -1:
        print(-1)
    else:
        print(min_time, meeting_node)
solve(N, M, S, T)
