def canFinish(numCourses, prerequisites):
    # Step 1: create graph
    graph = [[] for _ in range(numCourses)]
    indegree = [0] * numCourses

    # Step 2: fill graph
    for a, b in prerequisites:
        graph[b].append(a)
        indegree[a] += 1

    # Step 3: queue for courses with no prereq
    queue = []
    for i in range(numCourses):
        if indegree[i] == 0:
            queue.append(i)
    count = 0

    # Step 4: process
    while queue:
        node = queue.pop(0)
        count += 1

        for nei in graph[node]:
            indegree[nei] -= 1
            if indegree[nei] == 0:
                queue.append(nei)

    # Step 5: check
    return count == numCourses


# -------- INPUT ----------
n = int(input("Enter number of courses: "))
m = int(input("Enter number of pairs: "))

pre = []
for _ in range(m):
    a, b = map(int, input().split())
    pre.append([a, b])

# -------- OUTPUT ----------
if canFinish(n, pre):
    print("YES, can finish all courses")
else:
    print("NO, cycle exists")