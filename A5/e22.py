def dfs(a, vis, matchR, graph):
    for j in graph[a]:
        if not vis[j]:
            vis[j] = True
            if matchR[j] == -1 or dfs(matchR[j], vis, matchR, graph):
                matchR[j] = a
                return True
    return False


def max_match(graph, n, m):
    matchR = [-1] * m
    res = 0

    for a in range(n):
        if dfs(a, [False]*m, matchR, graph):
            res += 1

    return res, matchR


# -------- INPUT --------
n = int(input("Applicants: "))
m = int(input("Jobs: "))

graph = [list(map(int, input(f"A{i}: ").split())) for i in range(n)]

res, matchR = max_match(graph, n, m)

print("\nMax Matching =", res)
for j in range(m):
    if matchR[j] != -1:
        print(f"A{matchR[j]} - J{j}")