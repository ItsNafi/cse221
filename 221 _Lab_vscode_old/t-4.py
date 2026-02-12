import sys
N=int(sys.stdin.readline())
arr=list(map(int, sys.stdin.readline().split()))
def bst(list_1,start, end):
    if start>end:
        return []
    mid=(start+end)//2
    root=[list_1[mid]]
    left=bst(list_1,start,mid-1)
    right=bst(list_1, mid+1, end)
    return root + left + right
result=bst(arr,0,N-1)
print(*result)
