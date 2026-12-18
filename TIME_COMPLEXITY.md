# ⏱️ Time Complexity Cheat Sheet

> Organized by syllabus categories. Mug this up in 5 mins before exam.

**Canonical implementation note:** the tested implementations in `algorithms/` sometimes use a different method from the syllabus example. In particular, canonical knapsack is dynamic programming `O(nW)` rather than branch-and-bound, canonical Dijkstra/Prim are dense `O(V²)` versions, and canonical LIS uses patience sorting `O(n log n)`. Use [`docs/ALGORITHM_INDEX.md`](docs/ALGORITHM_INDEX.md) as the authoritative implementation-specific complexity matrix.

---

## 1. Iterative & Recursive Algorithms

| Algorithm | Time Complexity | Space | One-line why |
|---|---|---|---|
| Sum of digits | O(log n) | O(1) | Number of digits = log₁₀(n), loop runs that many times |
| Factorial | O(n) | O(n) recursive / O(1) iterative | Just multiplies n times |
| Power x^n (naive) | O(n) | O(1) | Multiply x, n times |
| Power x^n (fast) | **O(log n)** | O(log n) | Split: x^n = x^(n/2) × x^(n/2), halves the problem each time |
| Binary Search | **O(log n)** | O(1) | Cuts array in half every step |
| Generate Permutations | **O(n!)** | O(n) | n choices × (n-1) × ... × 1 |
| Insertion Sort | O(n²) worst / **O(n)** best | O(1) | Best = already sorted, worst = reverse sorted |

---

## 2. Backtracking Algorithms

| Algorithm | Time Complexity | Space | One-line why |
|---|---|---|---|
| Generate All Subsets | **O(2ⁿ)** | O(n) | Each element is either IN or OUT → 2 choices per element |
| N-Queens | **O(n!)** | O(n) | Try n positions in row 1, n-1 in row 2... (rough bound) |
| Word Search in 2D Grid | **O(m × n × 4^L)** | O(L) | For each cell (m×n), explore 4 directions up to L depth |

> **m,n** = grid rows/cols, **L** = length of word to find

---

## 3. Branch and Bound Algorithms

| Algorithm | Time Complexity | Space | One-line why |
|---|---|---|---|
| 0-1 Knapsack (B&B) | O(2ⁿ) worst | O(n) | Worst case = explore all item subsets, but pruning cuts it down |
| TSP (B&B) | O(n!) worst | O(n) | Worst = try every city ordering. B&B prunes bad branches early |
| Job Sequencing w/ Deadlines | **O(n log n)** | O(n) | Sort jobs by profit, greedy slot assignment |

> **Key idea:** B&B is exponential in worst case but *much faster in practice* because it prunes branches where the bound is worse than the best found so far.

---

## 4. Divide and Conquer Algorithms

| Algorithm | Time Complexity | Space | One-line why |
|---|---|---|---|
| Find Max in List | **O(n)** | O(log n) | Still visit every element once |
| Power x^n = x^(n/2) × x^(n/2) | **O(log n)** | O(log n) | Halves the problem each recursive call |
| Merge Sort | **O(n log n)** | O(n) | log n levels of splitting, O(n) work per level to merge |
| Counting Inversions (via Merge Sort) | **O(n log n)** | O(n) | Piggybacks on merge sort, counts during merge step |
| Quick Sort | O(n log n) avg / **O(n²)** worst | O(log n) | Worst = pivot always picks smallest/largest (unbalanced split) |
| Closest Pair of Points | **O(n log n)** | O(n) | Sort once, then divide+conquer with the strip trick |

> **Master theorem shortcut:**  
> T(n) = 2T(n/2) + O(n)  →  **O(n log n)** (Merge Sort, Inversions, Closest Pair)  
> T(n) = T(n/2) + O(1)   →  **O(log n)** (Binary Search, Fast Power)

---

## 5. Iterative Improvement Algorithms

| Algorithm | Time Complexity | Space | One-line why |
|---|---|---|---|
| Ford-Fulkerson (Max Flow) | **O(E × max_flow)** | O(V+E) | Each BFS finds one augmenting path, adds at least 1 flow unit |
| Edmonds-Karp (BFS-based Ford-Fulkerson) | **O(V × E²)** | O(V+E) | BFS guarantees shortest path augmentation, bounded iterations |
| Max Bipartite Matching | **O(V × E)** | O(V+E) | For each unmatched vertex (V), run DFS to find augmenting path (E) |
| Stable Matching (Gale-Shapley) | **O(n²)** | O(n²) | n men can propose at most n times each → n² total proposals |

> **V** = vertices, **E** = edges, **n** = number of pairs in stable matching

---

## 6. Dynamic Programming Algorithms

| Algorithm | Time Complexity | Space | One-line why |
|---|---|---|---|
| Fibonacci (DP/Memo) | **O(n)** | O(n) | Compute each value once, store it |
| Longest Increasing Subsequence (LIS) | O(n²) DP / **O(n log n)** binary search | O(n) | n² = check all pairs; n log n = maintain sorted list + binary search |
| Longest Decreasing Subsequence (LDS) | **O(n²)** or O(n log n) | O(n) | Same as LIS, just reverse comparison |
| Longest Palindromic Subsequence (LPS) | **O(n²)** | O(n²) | Fill n×n table: each cell depends on subproblems |
| Climbing Stairs (count ways) | **O(n)** | O(1) | Like Fibonacci — each stair depends on 2 previous |
| Grid Min Cost | **O(m × n)** | O(m×n) | Fill each cell once using top and left neighbors |
| Skyline Problem | **O(n log n)** | O(n) | Use sweep line + sorted structure |
| Course Scheduler (Topological Sort) | **O(V + E)** | O(V+E) | Visit every node and edge once |

---

## 7. Greedy Algorithms

| Algorithm | Time Complexity | Space | One-line why |
|---|---|---|---|
| Prim's MST (naive) | O(V²) | O(V) | For each V, scan all V vertices to find minimum edge |
| Prim's MST (with min-heap) | **O(E log V)** | O(V+E) | Heap speeds up finding the minimum edge |
| Dijkstra's (naive) | O(V²) | O(V) | Same scan logic as Prim's naive |
| Dijkstra's (with min-heap) | **O((V+E) log V)** | O(V+E) | Heap pops/pushes in O(log V) |
| Kruskal's MST | **O(E log E)** | O(V) | Dominated by sorting all edges |
| Huffman Coding | **O(n log n)** | O(n) | Build a min-heap of n chars, merge n-1 times (each O(log n)) |
| Task Scheduler (Candy/similar) | **O(n)** or **O(n log n)** | O(n) | Linear scan or count-based formula |

---

## Quick Memory Tricks

| Complexity | What it means | Example |
|---|---|---|
| O(1) | Instant — doesn't grow | Array index lookup |
| O(log n) | Super fast — halves each step | Binary search |
| O(n) | Linear — one pass | Find max |
| O(n log n) | Fast sorting territory | Merge sort, Dijkstra |
| O(n²) | Nested loops | Insertion sort worst, LIS naive |
| O(2ⁿ) | Exponential — doubles each element | Subsets, Knapsack worst |
| O(n!) | Factorial — insanely slow | Permutations, TSP brute force |

---

## Complexity Order (slowest to fastest)

```
O(n!) > O(2ⁿ) > O(n²) > O(n log n) > O(n) > O(log n) > O(1)
 TSP     subsets  nested   mergesort   linear   binSearch  constant
```
