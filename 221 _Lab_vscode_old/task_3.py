import sys
sys.setrecursionlimit(10**7)
input_1 = sys.stdin.readline
N, M = map(int, input_1().split())
ed = []
for _ in range(M):
    u, v, w = map(int, input_1().split())
    ed.append((w, u, v))
class DSU:
    def __init__(self, n):
        self.parent = list(range(n+1))
        self.rank = [0]*(n+1)
    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x
    def union(self, a, b):
        a = self.find(a)
        b = self.find(b)
        if a == b:
            return False
        if self.rank[a] < self.rank[b]:
            a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]:
            self.rank[a] += 1
        return True
ed.sort()
dsu = DSU(N)
mst_ed = []
mst_cost = 0
for w,u,v in ed:
    if dsu.union(u,v):
        mst_ed.append((u,v,w))
        mst_cost += w

if len(mst_ed) != N-1:
    print(-1)
    exit()
adj = [[] for _ in range(N+1)]
for u,v,w in mst_ed:
    adj[u].append((v,w))
    adj[v].append((u,w))
LOG = 11  # ~ log2(1000)
parent = [[-1]*(N+1) for _ in range(LOG)]
max_edge = [[0]*(N+1) for _ in range(LOG)]
depth = [0]*(N+1)

def dfs(u, p):
    for (nx, w) in adj[u]:
        if nx == p:
            continue
        depth[nx] = depth[u] + 1
        parent[0][nx] = u
        max_edge[0][nx] = w
        dfs(nx, u)
dfs(1, -1)
for i in range(1, LOG):
    for v in range(1, N+1):
        if parent[i-1][v] != -1:
            parent[i][v] = parent[i-1][parent[i-1][v]]
            max_edge[i][v] = max(max_edge[i-1][v], max_edge[i-1][parent[i-1][v]])
def get_max_edge(u,v):
    if depth[u] < depth[v]:
        u, v = v, u
    diff = depth[u] - depth[v]
    max_w = 0
    # Lift u up
    for i in range(LOG):
        if diff & (1 << i):
            max_w = max(max_w, max_edge[i][u])
            u = parent[i][u]
    if u == v:
        return max_w
    for i in reversed(range(LOG)):
        if parent[i][u] != parent[i][v]:
            max_w = max(max_w, max_edge[i][u], max_edge[i][v])
            u = parent[i][u]
            v = parent[i][v]
    max_w = max(max_w, max_edge[0][u], max_edge[0][v])
    return max_w
mst_set = set()
for u,v,w in mst_ed:
    if u > v:
        u,v = v,u
    mst_set.add((u,v,w))

ans = float('inf')
for w,u,v in ed:
    if u > v:
        u,v = v,u
    if (u,v,w) in mst_set:
        continue
    max_w = get_max_edge(u,v)
    new_cost01 = mst_cost - max_w + w
    if new_cost01 > mst_cost:
        ans = min(ans, new_cost01)

print(ans if ans != float('inf') else -1)