graph = {
    1: [2, 7],
    2: [3, 6],
    3: [4, 5],
    4: [],
    5: [],
    6: [],
    7: [8, 10],
    8: [9],
    9: [],
    10: []
}

def dfs(graph, node):
    print(node, end=" ")

    for neighbour in graph[node]:
        dfs(graph, neighbour)

dfs(graph, 1)
