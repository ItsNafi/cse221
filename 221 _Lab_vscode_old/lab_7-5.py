from collections import deque
import sys
def solve():
    input = sys.stdin.read
    data = input().splitlines()
    N, M = map(int, data[0].split())
    u = list(map(int, data[1].split()))
    v = list(map(int, data[2].split()))
    w = list(map(int, data[3].split()))
    adj = [[] for _ in range(N + 1)]
    for i in range(M):
        adj[u[i]].append((v[i], w[i])) 
    inf = float('inf')

    dist = [[inf, inf] for _ in range(N + 1)]  
    dist[1][0] = 0  
    queue = deque([(1, 0)]) 
    while queue:
        u, parity = queue.popleft()
        current_dist = dist[u][parity]
        for v_next, weight in adj[u]:
            next_parity = 1 - parity  
            if weight % 2 == next_parity: 
                next_dist = current_dist + weight
                if next_dist < dist[v_next][next_parity]:
                    dist[v_next][next_parity] = next_dist
                    queue.append((v_next, next_parity))
    result = min(dist[N][0], dist[N][1])
    if result == inf:
        print(-1)
    else:
        print(result)
solve()