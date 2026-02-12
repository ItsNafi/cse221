from collections import defaultdict, deque
import heapq
def Find(N, words):
    graph = defaultdict(set)
    ind = defaultdict(int)
    characters = set()  
    for i in range(N - 1):
        word1, word2 = words[i], words[i + 1]
        min_length = min(len(word1), len(word2))
        difference = False
        for j in range(min_length):
            if word1[j] != word2[j]:
                if word2[j] not in graph[word1[j]]:
                    graph[word1[j]].add(word2[j])
                    ind[word2[j]] += 1
                difference = True
                break
        if not difference and len(word1) > len(word2):
            return -1
        characters.update(word1)
        characters.update(word2)
    min_heap = []
    for j in characters:
        if ind[j] == 0:
            heapq.heappush(min_heap, j)
    result = []
    while min_heap:
        current = heapq.heappop(min_heap)
        result.append(current)
        for neighbor in graph[current]:
            ind[neighbor] -= 1
            if ind[neighbor] == 0:
                heapq.heappush(min_heap, neighbor)
    if len(result) != len(characters):
        return -1
    return ''.join(result)
def solve():
    N = int(input())
    words = [input().strip() for i in range(N)]
    result = Find(N, words)
    
    if result == -1:
        print(-1)
    else:
        print(result)
solve()