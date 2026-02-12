import sys
data_1=sys.stdin.readline().strip().split()
size=int(data_1[0])
x=int(data_1[1])-1
list_1=[]
data_2=sys.stdin.readline().split( )
for i in range(size):
    if i==x:
        for j in range(x,-1,-1):
            list_1.append(int(data_2[j]))
stor=""            
for i in range(len(list_1)):
    if i==len(list_1)-1:
        stor+=str(list_1[i])
    else:
        stor+=str(list_1[i])+" "
print(f"{stor}")            

