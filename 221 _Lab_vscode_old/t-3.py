import sys
z=list(map(int,sys.stdin.readline().split()))
num1=int(z[0])
num2=int(z[1])
x=107
def fast(num1,num2,x):
    result=1
    while num2>0:
        if num2%2==1:
            result=(result*num1)%x
        num1=(num1*num1)%x
        num2//=2
    return result
result=fast(num1,num2,x)
print(result)
        