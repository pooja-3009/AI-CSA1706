graph = {
    1: [2, 3],
    2: [5, 6],
    3: [4, 7],
    4: [8],
    5: [],
    6: [],
    7: [],
    8: []
}

def dfs(graph, node):
    print(node, end=" ")

    for neighbour in graph[node]:
        dfs(graph, neighbour)

dfs(graph, 1)
