from collections import deque

# BFS to find augmenting path
def bfs(capacity, s, t, parent):
    n = len(capacity)
    visited = [False] * n
    queue = deque([s])
    visited[s] = True

    while queue:
        u = queue.popleft()

        for v in range(n):
            if not visited[v] and capacity[u][v] > 0:
                parent[v] = u
                visited[v] = True
                queue.append(v)

    return visited[t]


# Ford-Fulkerson Algorithm
def max_flow(capacity, source, sink):
    n = len(capacity)
    parent = [-1] * n
    flow = 0

    while bfs(capacity, source, sink, parent):
        path_flow = float('inf')
        v = sink

        # Find minimum capacity in path
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, capacity[u][v])
            v = u

        # Update capacities
        v = sink
        while v != source:
            u = parent[v]
            capacity[u][v] -= path_flow
            capacity[v][u] += path_flow
            v = u

        flow += path_flow

    return flow


# Example graph (your question)
graph = [
    [0,16,13,0,0,0],
    [0,0,10,12,0,0],
    [0,4,0,0,14,0],
    [0,0,9,0,0,20],
    [0,0,0,7,0,4],
    [0,0,0,0,0,0]
]

source = 0
sink = 5

print("Maximum Flow =", max_flow(graph, source, sink))