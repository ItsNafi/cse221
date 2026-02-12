import sys
def solve():
    N = int(sys.stdin.readline()) 
    x, y = map(int, sys.stdin.readline().split()) 
    
    moves = [
        (x-1, y), (x+1, y), (x, y-1), (x, y+1),  
        (x-1, y-1), (x-1, y+1), (x+1, y-1), (x+1, y+1)
    ]
    
    true_moves = []
    for j in moves:
        new_x, new_y = j
        if 1 <= new_x <= N and 1 <= new_y <= N:
            true_moves.append(j)
    true_moves.sort()
    
    print(len(true_moves))
    for i in true_moves:
        print(i[0], i[1])

solve()