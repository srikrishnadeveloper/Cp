# Canonical algorithm index

This index describes the tested implementation layer in `algorithms/`. It is the authoritative map for what is intended to be reusable. Loose root scripts, assignment folders, and `study/` files are historical learning artifacts unless they explicitly import from this package.

Complexities below describe the implementations actually present in this repository, not the fastest possible implementation in the literature.

| Function | Category | Contract | Time | Space | Verification |
|---|---|---|---|---|---|
| `insertion_sort(values)` | sorting | Returns a sorted copy; input is not mutated | O(n²) worst/average, O(n) best | O(n) output copy, O(1) auxiliary | deterministic fixtures + generated comparison with `sorted()` |
| `merge_sort(values)` | sorting / divide and conquer | Returns a stable sorted copy | O(n log n) | O(n) | fixtures + generated comparison with `sorted()` |
| `binary_search(sorted_values, target)` | searching | Returns a matching index or `-1`; duplicates may return any match | O(log n) | O(1) | every-position, absent, and duplicate tests |
| `counting_inversions(values)` | divide and conquer | Counts `i < j` where `values[i] > values[j]` | O(n log n) | O(n) | known fixtures + naive O(n²) oracle on generated cases |
| `kth_largest(values, k)` | selection / divide and conquer | Returns 1-based kth largest | average O(n), worst O(n²) | O(n) input copy + recursion | fixtures + sorted-order oracle + invalid/non-integer `k` checks |
| `closest_pair(points)` | computational geometry / divide and conquer | Returns `(distance, point_a, point_b)` for finite two-dimensional points | O(n log n) | O(n) | fixture + brute-force pair oracle on generated point sets + malformed/non-finite validation |
| `subsets(items)` | backtracking | Returns all subsets without mutating input | O(n 2ⁿ) including output | O(n) recursion | exact ordering fixture, count/uniqueness, input-copy test |
| `permutations(items)` | backtracking | Returns all permutations without mutating input | O(n n!) including output | O(n) recursion | count/content/permutation validity tests |
| `solve_n_queens(n)` | backtracking | Returns all row-indexed queen placements | exponential in search/output | O(n) recursion | known counts for n=1–4 + conflict validation for n=5 + integer-input validation |
| `min_cost_path(grid)` | dynamic programming | Minimum top-left to bottom-right cost moving right/down | O(mn) | O(n) | fixture, single-row/column, invalid-shape, and NaN-cost validation |
| `longest_increasing_subsequence_length(values)` | dynamic programming | Strict LIS length | O(n log n) | O(n) | fixtures + brute-force subset oracle on small generated arrays |
| `longest_palindromic_subsequence_length(text)` | dynamic programming | LPS length | O(n²) | O(n²) | fixtures + brute-force subsequence oracle on small generated strings |
| `knapsack_01(weights, values, capacity)` | dynamic programming | Returns `(best_value, selected_indices)` | O(nW), pseudo-polynomial | O(nW) reconstruction table | fixture/reconstruction + exhaustive subset oracle + NaN-value validation |
| `course_order(num_courses, prerequisites)` | graph / topological sort | Returns a valid order or `None` for a cycle | O(V + E) | O(V + E) | fixture positions, cycle tests, generated DAG validation, integer count/id validation |
| `can_finish_courses(num_courses, prerequisites)` | graph / topological sort | Boolean feasibility wrapper | O(V + E) | O(V + E) | cyclic and acyclic fixtures |
| `dijkstra_naive(graph, source)` | graph shortest path | Dense adjacency-matrix shortest distances; zero means no edge | O(V²) | O(V) | fixture, disconnected-node, negative-weight validation, integer-source validation |
| `prim_mst(graph)` | greedy MST | Dense Prim MST for connected symmetric matrix | O(V²) | O(V) | known MST weight + agreement with Kruskal on generated graphs |
| `kruskal_mst(num_vertices, edges)` | greedy MST | Minimum spanning forest/tree using union-find | O(E log E) | O(V) | known MST weight + agreement with Prim on generated graphs + NaN-weight/integer-endpoint validation |
| `edmonds_karp(capacity, source, sink)` | network flow | Maximum flow for directed non-negative capacity map | O(V E²) | O(V + E) | CLRS-style 23-flow network, conservation/min-cut invariants, simple/zero-flow, negative/NaN/infinite capacity validation |
| `bipartite_matching(graph)` | matching | Maximum left-to-right matching with disjoint vertex identities | O(V E) | O(V + E) | fixture validity + exhaustive recursive oracle on generated instances + side-collision validation |
| `stable_matching(men_preferences, women_preferences)` | matching / iterative improvement | Man-optimal Gale-Shapley matching with disjoint side identities | O(n²) | O(n²) ranking table | fixture + generated blocking-pair stability checks + exact-permutation/side-collision validation |
| `tsp_branch_and_bound(graph, start=0)` | branch and bound | Exact small-graph `(cost, cyclic_path)` | O(n!) worst | O(n) recursion | repeat-call purity + brute-force permutation oracle + integer-start validation |
| `huffman_codes(frequencies)` | greedy compression | Prefix-free Huffman codes | O(n log n) | O(n) | empty/single/two-symbol edge cases, known weighted length, prefix-free property, negative/NaN frequency validation |
| `weighted_code_length(frequencies, codes)` | compression analysis | Sum of frequency × code length | O(n) | O(1) extra | used to verify known Huffman optimum of 224 |

## Deliberate scope boundary

Implemented here does **not** mean every historical draft has been repaired or endorsed. In particular, job sequencing, skyline, maximum binary tree, task scheduling, candy allocation, and some experimental assignment variants remain uncanonicalized. They can be promoted later only after receiving the same purity, documentation, and oracle-backed test treatment.

## Legacy artifact policy

The original coursework folders and remaining loose scripts are preserved as learning evidence; earlier versions of root scripts additionally remain available in git history. Legacy files may contain incomplete, interactive, duplicate, or incorrect experiments. A few root scripts are now explicit compatibility examples that delegate to canonical implementations. The verification harness reports the legacy compile boundary separately instead of hiding it. Canonical correctness claims apply only to the functions listed above.
