import sys
def solve():
    N, M = map(int, sys.stdin.readline().split())
    
    u = list(map(int, sys.stdin.readline().split()))
    v = list(map(int, sys.stdin.readline().split()))
    indegree = [0] * (N + 1)  
    outdegree = [0] * (N + 1)  
    for i in range(M):
        outdegree[u[i]] += 1
        indegree[v[i]] += 1
    result = []
    for i in range(1, N + 1):
        result.append(indegree[i] - outdegree[i])
    
    print(" ".join(map(str, result)))

solve()