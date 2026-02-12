import sys
from collections import defaultdict
def solve():
    N, M = map(int, sys.stdin.readline().split())
    u = list(map(int, sys.stdin.readline().split()))
    v = list(map(int, sys.stdin.readline().split()))
    dict1 = defaultdict(int)  
    for i in range(M):
        dict1[u[i]] += 1
        dict1[v[i]] += 1
    odd_count = 0
    for node in dict1:
        if dict1[node] % 2 != 0:
            odd_count += 1
    if odd_count == 0 or odd_count == 2:
        print("YES")
    else:
        print("NO")
solve()