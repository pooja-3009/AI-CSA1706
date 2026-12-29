graph = {
    0: [1],
    1: [2, 3],
    2: [3, 4],
    3: [],
    4: [5, 6],
    5: [],
    6: []
}

visited = set()

def dfs(graph, node):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbour in graph[node]:
            dfs(graph, neighbour)

dfs(graph, 0)
