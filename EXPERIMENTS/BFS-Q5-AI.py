from collections import deque

graph = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1, 5, 6],
    4: [2],
    5: [2, 3],
    6: [3]
}

def bfs(graph, start):
    visited = {start}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

bfs(graph, 1)
