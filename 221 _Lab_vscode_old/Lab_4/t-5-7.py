import sys
import math

def solve():
    N, Q = map(int, input().split())
    graph1 = [[] for _ in range(N + 1)]
    for i in range(1, N + 1):
        for j in range(1, N + 1):
            if i != j and math.gcd(i, j) == 1:
                graph1[i].append(j)
    for i in range(1, N + 1):
        graph1[i].sort()
    for _ in range(Q):
        X, K = map(int, input().split())
        if K <= len(graph1[X]):
            print(graph1[X][K - 1])
        else:
            print(-1)

solve()