import sys
def compute_sum_modulo(a, n, m):
    if n % 2 == 0:
        sum_1 = (n // 2) * (n + 1) % m
    else:
        sum_1 = n * ((n + 1) // 2) % m
    result = (a * sum_1) % m
    return result

def mod():
    input = sys.stdin.read
    data = input().split()
    
    T = int(data[0])
    index = 1
    results = []
    
    for _ in range(T):
        a = int(data[index])
        n = int(data[index + 1])
        m = int(data[index + 2])
        index += 3
        results.append(str(compute_sum_modulo(a, n, m)))
    #print(results)    
if __name__ == "__mod__":
    print(mod())

