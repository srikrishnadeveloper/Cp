from typing import List

def minimumTimeRequired(jobs: List[int], k: int) -> int:
    jobs.sort(reverse=True)
    workers = [0] * k
    self_ans = [float('inf')]

    def backtrack(index):
        if index == len(jobs):
            self_ans[0] = min(self_ans[0], max(workers))
            return

        seen = set()
        for i in range(k):
            if workers[i] in seen:
                continue
            if workers[i] + jobs[index] >= self_ans[0]:
                continue
            seen.add(workers[i])
            workers[i] += jobs[index]
            backtrack(index + 1)
            workers[i] -= jobs[index]

    backtrack(0)
    return self_ans[0]

# Sample Input
jobs = [3, 2, 3]
k = 3
print("Minimum maximum working time:", minimumTimeRequired(jobs, k))  # Output: 3

jobs2 = [1, 2, 4, 7, 8]
k2 = 2
print("Minimum maximum working time:", minimumTimeRequired(jobs2, k2))  # Output: 11
