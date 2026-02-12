import sys
data=sys.stdin.readline().strip()
data_1=int(data)
arr1=sys.stdin.readline().split( )
arr=[]
for i in range(data_1):
    arr.append(int(arr1[i]))
def bubbleSort(arr):                                                    
    for i in range(data_1-1):
        flag=False
        for j in range(data_1-i-1): 
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                flag=True
        if not flag:
            break

bubbleSort(arr)
stor=""
for i in range(len(arr)):
    if i!=len(arr)-1:
        stor +=str(arr[i])+" "
    else:
        stor+=str(arr[i])
print(f"{stor}")            

        