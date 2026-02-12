import sys
data=sys.stdin.readline().strip()
data_1=int(data)
for i in range(data_1):
    x=int(sys.stdin.readline().strip())
    stor=int(x)*(int(x)+1)
    stor_1=stor//2
    print(f"{stor_1}")