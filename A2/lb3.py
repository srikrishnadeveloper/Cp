def backtrack(emp):
    if emp == n:
        solutions.append(assign[:])
        return

    for task in range(n):
        if not used[task] and conflict[emp][task] == 0:
            assign[emp] = task
            used[task] = True
            backtrack(emp + 1)
            used[task] = False


# Input
n = 3
conflict = [
    [0, 1, 0],
    [0, 0, 1],
    [1, 0, 0]
]

assign = [-1] * n
used = [False] * n
solutions = []

backtrack(0)

# Output
print("Valid Assignments:")
for sol in solutions:
    for i in range(n):
        print(f"Employee {i+1} → Task {sol[i]+1}")
    print()
