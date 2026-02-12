import sys
N=int(sys.stdin.readline())
arr=list(map(int, sys.stdin.readline().split()))
arr_2=[float("-inf")]

def mergeSort(arr,x):
    if (len(arr) <= 1):
        return arr
    mid = len(arr) // 2
    left = mergeSort(arr[:mid],x)
    right = mergeSort(arr[mid:],x)
    return merge(left, right, x)

def merge(left, right,x):
    a =[]
    a.extend(left)
    a.extend(right)
    i, j= 0, 0
    while (i < len(left) and j < len(right)):
            sum=left[i]+(right[j]**2)
            x[0]=max(x[0],sum)
            j+=1
    if (j >= len(right)):
        i+=1
        j=0
    return a
                      
        

sorted_arr=mergeSort(arr,arr_2)
print(arr_2[0])          
