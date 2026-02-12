import sys
data_1 = sys.stdin.read().splitlines()
N, M = map(int, data_1[0].split())
u = list(map(int, data_1[1].split()))
v = list(map(int, data_1[2].split()))
w = list(map(int, data_1[3].split()))
adj_list = {i: [] for i in range(1, N + 1)}
for i in range(M):
    adj_list[u[i]].append((v[i], w[i]))

for i in range(1, N + 1):
    if adj_list[i]:
        print(f"{i}: " + " ".join(f"({dst},{wt})" for dst, wt in adj_list[i]))
    else:
        print(f"{i}:")