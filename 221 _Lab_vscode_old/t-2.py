import sys
N=int(sys.stdin.readline())
arr=list(map(int, sys.stdin.readline().split()))
def max_pair(arr, left, right):
    if left == right:
        return float("-inf")
    if right - left == 1:
        return arr[left] + arr[right]**2
    #if right-left==1:
        #return arr[left]+arr[right]**2
    mid=(left+right)//2
    left_max_value = max_pair(arr, left, mid)
    right_max_value = max_pair(arr, mid + 1, right)

    left_best=max(arr[left:mid+1])
    right_best=max(arr[mid+1:right+1])

    cross_max_value =left_best+right_best**2

    return max(left_max_value, right_max_value, cross_max_value)

result = max_pair(arr, 0, N - 1)
print(result)
    
    