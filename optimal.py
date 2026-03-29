best = 0

def bound(jobs, i, time, current):
    total = current
    remaining_time = 10  # assume max time window

    for j in range(i, len(jobs)):
        dur, pri, _ = jobs[j]
        if dur <= remaining_time:
            total += pri
            remaining_time -= dur
        else:
            total += pri * (remaining_time / dur)
            break

    return total


def branch_and_bound(jobs, i, time, current):
    global best

    if bound(jobs, i, time, current) <= best:
        return

    if i == len(jobs):
        best = max(best, current)
        return

    duration, priority, deadline = jobs[i]

    # TAKE
    if time + duration <= deadline:
        branch_and_bound(jobs, i+1,
                         time + duration,
                         current + priority)

    # SKIP
    branch_and_bound(jobs, i+1, time, current)


jobs = [
    (2, 50, 4),
    (1, 40, 2),
    (2, 30, 3)
]

jobs.sort(key=lambda x: x[1]/x[0], reverse=True)

branch_and_bound(jobs, 0, 0, 0)

print("Maximum Priority =", best)