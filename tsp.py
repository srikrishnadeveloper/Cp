import math

best = math.inf
best_path = []

# 🔹 Lower bound function
def lower_bound(graph, visited):
    n = len(graph)
    lb = 0
    
    for i in range(n):
        if not visited[i]:
            # take minimum outgoing edge
            min_edge = math.inf
            for j in range(n):
                if i != j and graph[i][j] < min_edge:
                    min_edge = graph[i][j]
            lb += min_edge

    return lb


# 🔹 Branch & Bound TSP
def tsp_bb(graph, path, visited, current_cost):
    global best, best_path
    n = len(graph)

    # If all nodes visited → return to start
    if len(path) == n:
        if graph[path[-1]][path[0]] != math.inf:
            total_cost = current_cost + graph[path[-1]][path[0]]

            if total_cost < best:
                best = total_cost
                best_path = path + [path[0]]
        return

    # Try all next nodes
    for i in range(n):
        if not visited[i] and graph[path[-1]][i] != math.inf:

            new_cost = current_cost + graph[path[-1]][i]

            # 🔥 BOUND CHECK (IMPORTANT)
            lb = lower_bound(graph, visited)
            if new_cost + lb >= best:
                continue  # prune

            # Choose
            visited[i] = True
            tsp_bb(graph, path + [i], visited, new_cost)

            # Backtrack
            visited[i] = False


# 🔹 Example graph (∞ = blocked)
graph = [
    [math.inf, 4, 2, 5],
    [4, math.inf, 1, 3],
    [2, 1, math.inf, 6],
    [5, 3, 6, math.inf]
]

n = len(graph)
visited = [False] * n
visited[0] = True  # start from node 0

tsp_bb(graph, [0], visited, 0)

print("Minimum Cost =", best)
print("Best Path =", best_path)