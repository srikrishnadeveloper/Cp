# CP / DAA algorithm study archive

A competitive-programming and design-analysis-of-algorithms study archive, now with a canonical tested implementation layer.

The repository intentionally contains two different kinds of material:

1. **Canonical implementations** in `algorithms/` — pure, documented, tested Python functions.
2. **Historical learning artifacts** in `A!/`, `A2/` … `A5/`, `study/`, and remaining loose legacy scripts — original coursework drafts, experiments, PDFs, images, and notes preserved for provenance. A few root scripts are now small compatibility examples that delegate to the canonical layer; their earlier draft forms remain in git history.

Use the canonical layer for correctness. Do not treat every historical draft as finished or correct.

## Quick start

No runtime dependencies beyond Python 3.10+ are required.

```bash
python3 scripts/verify_repo.py
```

Or run the test suite and deterministic algorithm showcase directly:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/demo_algorithms.py
```

Use an implementation:

```python
from algorithms import edmonds_karp, kruskal_mst, longest_increasing_subsequence_length

print(longest_increasing_subsequence_length([10, 9, 2, 5, 3, 7, 101, 18]))  # 4
print(kruskal_mst(4, [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]))
print(edmonds_karp({"s": {"t": 5}, "t": {}}, "s", "t"))  # 5
```

## Canonical algorithm coverage

The tested spine currently covers:

- sorting/searching/selection: insertion sort, merge sort, binary search, counting inversions, kth largest, closest pair
- backtracking: subsets, permutations, N-Queens
- dynamic programming: grid minimum cost, LIS, LPS, 0/1 knapsack, course schedule/topological ordering
- graphs/flows/matching: dense Dijkstra, Prim, Kruskal, Edmonds-Karp, bipartite matching, Gale-Shapley stable matching, exact small-graph TSP branch-and-bound
- greedy compression: Huffman codes and weighted code length

The authoritative complexity/verification matrix is in [`docs/ALGORITHM_INDEX.md`](docs/ALGORITHM_INDEX.md). The exam-oriented cheat sheet remains in [`TIME_COMPLEXITY.md`](TIME_COMPLEXITY.md).

## Repository map

```text
algorithms/             canonical tested implementations
tests/                  deterministic, generated, and oracle-backed tests
docs/ALGORITHM_INDEX.md complexity and verification matrix
scripts/verify_repo.py  one-command verification harness
TIME_COMPLEXITY.md      exam complexity cheat sheet
A!/ A2/ ... A5/         original assignment workspaces and documents
study/                  original experiment/study files
*.py at repository root mixed legacy drafts plus canonical compatibility examples
```

## Verification model

`python3 scripts/verify_repo.py` verifies three separate things:

- canonical package/test files compile cleanly;
- the canonical unittest suite passes;
- the historical archive boundary is reported honestly, including legacy files that remain incomplete or syntax-invalid.

That separation is deliberate: the project preserves the learning trail without allowing broken drafts to masquerade as trusted implementations.

## Design principles

- pure functions over import-time input prompts;
- explicit validation over silent assumptions;
- oracle-backed tests over print-only evidence;
- precise complexity claims for the implementation actually present;
- preserve historical coursework without confusing it with canonical code;
- standard-library-first, offline reproducible verification.
