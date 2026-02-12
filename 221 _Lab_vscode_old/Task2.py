import sys
input= sys.stdin.read
data=input().split()
n =int(data[0])
m=int(data[1])
edges=[]
index_1=2
for i in range(m):
    u=int(data[index_1])
    v=int(data[index_1+1])
    w=int(data[index_1+2])
    edges.append((w, u, v))
    index_1 += 3
edges.sort()
p= list(range(n + 1))
r=[0]*(n+1)
def find(x):
    if p[x] != x:
        p[x] = find(p[x])
    return p[x]
def Nice_t(x, y):
    rx = find(x)
    ry = find(y)
    if rx == ry:
        return False
    if r[rx] < r[ry]:
        p[rx] = ry
    else:
        p[ry] = rx
        if r[rx] == r[ry]:
            r[rx] += 1
    return True
total = 0
for w, u, v in edges:
    if Nice_t(u, v):
        total += w
print(total)
