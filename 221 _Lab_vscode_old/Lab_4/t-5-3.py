import sys
data_1 = sys.stdin.read().splitlines()

N = int(data_1[0])

adj_matrix = [[0] * N for _ in range(N)]

for i in range(1, N + 1):
    data = list(map(int, data_1[i].split()))
    k = data[0]  
    for j in range(1, k + 1):
        adj_matrix[i-1][data[j]] = 1  

for row in adj_matrix:
    print(" ".join(map(str, row)))