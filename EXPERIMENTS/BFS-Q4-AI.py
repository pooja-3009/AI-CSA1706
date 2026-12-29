from collections import deque

graph = {
    0: [1],
    1: [2, 3],
    2: [3, 4],
    3: [],
    4: [5, 6],
    5: [],
    6: []
}

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

bfs(graph, 0)
