import sys
data_1=sys.stdin.readline().strip().split()
N, M=map(int, data_1)
adj_matrix = [[0] * N for i in range(N)]
for i in range(M):
    u, v, w = map(int, sys.stdin.readline().split())
    adj_matrix[u-1][v-1] = w  

for row in adj_matrix:
    print(" ".join(map(str, row)))