class Solution:
    def minimumTimeRequired(self, jobs, k):
        jobs.sort(reverse=True)          # big jobs first
        workers = [0] * k
        self.ans = sum(jobs)

        def dfs(i):
            if i == len(jobs):
                self.ans = min(self.ans, max(workers))
                return  

            seen = set()
            for w in range(k):
                if workers[w] in seen:
                    continue
                seen.add(workers[w])

                workers[w] += jobs[i]
                if workers[w] < self.ans:   # pruning
                    dfs(i + 1)
                workers[w] -= jobs[i]

                if workers[w] == 0:        # symmetry pruning
                    break

        dfs(0)
        return self.ans
