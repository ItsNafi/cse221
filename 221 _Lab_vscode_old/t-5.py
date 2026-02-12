import sys
n=int(sys.stdin.readline())
in_order=list(map(int, sys.stdin.readline().split()))
pre_order=list(map(int, sys.stdin.readline().split()))
def post_order(in_order,pre_order):
    if len(in_order)==0 or len(pre_order)==0:
        return []
    root=pre_order[0]
    root_index=in_order.index(root)
    #left=post_order((pre_order[1:1+root_index]),(in_order[:root_index]))
    #right=post_order((pre_order[1+root_index:]),(in_order[root_index+1:]))
    left = post_order(in_order[:root_index], pre_order[1:1+root_index])
    right = post_order(in_order[root_index+1:], pre_order[1+root_index:])
    return left + right + [root]


post_order_result = post_order(in_order,pre_order)
print(*post_order_result)