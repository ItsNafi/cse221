import sys
N=int(sys.stdin.readline())
arr=list(map(int,sys.stdin.readline().split()))
sum=[0]
def merge(left,right,x):
    a=[0]*(len(left)+len(right))
    i,j,k=0,0,0
    while (i<len(left) and j<len(right)):
        if (left[i]<=right[j]):
            a[k]=left[i]
            i+=1
        else:
            a[k]=right[j]
            j+=1
            x[0]+=(len(left)-i)
        k+=1
    while (i<len(left)):
        a[k]=left[i]
        i+=1
        k+=1
        #x+=1
    while (j< len(right)):
        a[k]=right[j]
        j+=1
        k+=1
    return a                   

def mergeSort(arr,x):
    if len(arr) <= 1:
        return arr
    else:
        mid = len(arr)//2
        a1 = mergeSort(arr[:mid],x)   
        a2 = mergeSort(arr[mid:],x)  
        return merge(a1, a2,x)
        
sorted_arr=mergeSort(arr,sum)
print(sum[0])
print(*sorted_arr)