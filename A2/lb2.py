def allPathsSourceTarget(graph):
    res = []
    target = len(graph) - 1

    def dfs(node, path):
        if node == target:
            res.append(path[:])
            return

        for nei in graph[node]:
            path.append(nei)
            dfs(nei, path)
            path.pop()

    dfs(0, [0])
    return res

def main():
    graph = [[1, 2], [3], [], [2]]
    result = allPathsSourceTarget(graph)
    print(result)

main()

