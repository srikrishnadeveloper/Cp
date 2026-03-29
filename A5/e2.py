def dfs(applicant, visited, matchR, graph):
    for job in graph[applicant]:
        if not visited[job]:
            visited[job] = True

            # If job is not assigned OR
            # previously assigned applicant can be reassigned
            if matchR[job] == -1 or dfs(matchR[job], visited, matchR, graph):
                matchR[job] = applicant
                return True
    return False


def max_bipartite_matching(graph, n_applicants, n_jobs):
    matchR = [-1] * n_jobs   # job -> applicant
    result = 0

    for applicant in range(n_applicants):
        visited = [False] * n_jobs
        if dfs(applicant, visited, matchR, graph):
            result += 1

    return result, matchR


# -------- MAIN PROGRAM --------
n_applicants = int(input("Enter number of applicants: "))
n_jobs = int(input("Enter number of jobs: "))

graph = []
print("\nEnter job connections for each applicant (space separated job indices):")

for i in range(n_applicants):
    jobs = list(map(int, input(f"A{i}: ").split()))
    graph.append(jobs)

max_match, matching = max_bipartite_matching(graph, n_applicants, n_jobs)

print("\nMaximum Matching Size =", max_match)
print("Matching:")
for job in range(n_jobs):
    if matching[job] != -1:
        print(f"A{matching[job]} – J{job}")