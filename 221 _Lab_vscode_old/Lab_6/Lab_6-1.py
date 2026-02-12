import sys
def find_course_order(N, M, pre_req):
    adj_list = {}  
    indegree = [0] * (N + 1)  

    for a, b in pre_req:
        if a not in adj_list:
            adj_list[a] = []
        adj_list[a].append(b)
        indegree[b] += 1
    queue = []
    for i in range(1, N + 1):
        if indegree[i] == 0:
            queue.append(i)
    order = []
    while queue:
        course = queue.pop(0)  
        order.append(course)
        
        if course in adj_list:
            for neighbor in adj_list[course]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
    
    if len(order) == N:
        return order
    else:
        return -1
input_data = sys.stdin.read().splitlines()
N, M = map(int, input_data[0].split())
pre_req = [tuple(map(int, line.split())) for line in input_data[1:M+1]]
result = find_course_order(N, M, pre_req)
if result == -1:
    print(-1)
else:
    print(" ".join(map(str, result)))