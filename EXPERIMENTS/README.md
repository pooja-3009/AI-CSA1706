BFS:

START

1. Define the graph using an adjacency list.
2. Initialize an empty visited set and a queue.
3. Insert the starting node into the queue.
4. Mark the starting node as visited.
5. While the queue is not empty:
      a. Remove the first node from the queue.
      b. Display the node.
      c. For each adjacent node:
            If the node is not visited:
                Mark it as visited.
                Insert it into the queue.
6. Repeat until the queue is empty.

STOP

------------------------------------------------------------

DFS:

START

1. Define the graph using an adjacency list.
2. Initialize an empty visited set.
3. Select the starting node.
4. Define the DFS function:
      a. If the current node is not visited:
            Mark the node as visited.
            Display the node.
      b. For each adjacent unvisited node:
            Recursively call the DFS function.
5. Call the DFS function with the starting node.
6. Continue until all reachable nodes are visited.

STOP
