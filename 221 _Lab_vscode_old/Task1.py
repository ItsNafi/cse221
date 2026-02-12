import sys
input= sys.stdin.read
data= input().split()
N=int(data[0])
K=int(data[1])
parent= list(range(N + 1))
size= [1] * (N + 1)
def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])  
    return parent[x]
def Nice_f(x, y):
    rootX = find(x)
    rootY = find(y)
    if rootX == rootY:
        return size[rootX]
    if size[rootX] < size[rootY]:
        rootX, rootY = rootY, rootX
    parent[rootY] = rootX
    size[rootX] += size[rootY]
    return size[rootX]
indx = 2
results = []
for i in range(K):
    a = int(data[indx])
    b = int(data[indx + 1])
    indx += 2
    results.append(Nice_f(a, b))
print('\n'.join(map(str, results)))
