"""Deterministic and oracle-backed tests for the canonical algorithm layer."""

from __future__ import annotations

import itertools
import math
import random
import unittest

from algorithms.graphs import _edmonds_karp_impl

from algorithms import (
    binary_search,
    bipartite_matching,
    can_finish_courses,
    closest_pair,
    counting_inversions,
    course_order,
    dijkstra_naive,
    edmonds_karp,
    huffman_codes,
    insertion_sort,
    knapsack_01,
    kruskal_mst,
    kth_largest,
    longest_increasing_subsequence_length,
    longest_palindromic_subsequence_length,
    merge_sort,
    min_cost_path,
    permutations,
    prim_mst,
    solve_n_queens,
    stable_matching,
    subsets,
    tsp_branch_and_bound,
    weighted_code_length,
)


class SortingSearchingTests(unittest.TestCase):
    def test_insertion_sort_fixture_and_input_copy(self):
        source = [7, 1, 4, 1, 5, -2]
        self.assertEqual(insertion_sort(source), sorted(source))
        self.assertEqual(source, [7, 1, 4, 1, 5, -2])

    def test_merge_sort_empty_single_and_duplicates(self):
        self.assertEqual(merge_sort([]), [])
        self.assertEqual(merge_sort([3]), [3])
        self.assertEqual(merge_sort([2, 1, 2, 1]), [1, 1, 2, 2])

    def test_sorts_match_python_oracle_on_generated_cases(self):
        rng = random.Random(42)
        for _ in range(30):
            values = [rng.randint(-30, 30) for _ in range(rng.randint(0, 25))]
            self.assertEqual(insertion_sort(values), sorted(values))
            self.assertEqual(merge_sort(values), sorted(values))

    def test_binary_search_finds_every_present_element(self):
        values = list(range(0, 40, 2))
        for index, value in enumerate(values):
            self.assertEqual(binary_search(values, value), index)

    def test_binary_search_absent_and_duplicate_cases(self):
        self.assertEqual(binary_search([1, 3, 5], 4), -1)
        found = binary_search([1, 2, 2, 2, 3], 2)
        self.assertIn(found, {1, 2, 3})

    def test_counting_inversions_fixtures(self):
        self.assertEqual(counting_inversions([1, 2, 3, 4]), 0)
        self.assertEqual(counting_inversions([4, 3, 2, 1]), 6)
        self.assertEqual(counting_inversions([7, 5, 3, 1]), 6)
        self.assertEqual(counting_inversions([2, 4, 1, 3, 5]), 3)

    def test_counting_inversions_matches_naive_oracle(self):
        rng = random.Random(7)
        for _ in range(25):
            values = [rng.randint(-10, 10) for _ in range(rng.randint(0, 12))]
            naive = sum(
                values[i] > values[j]
                for i in range(len(values))
                for j in range(i + 1, len(values))
            )
            self.assertEqual(counting_inversions(values), naive)

    def test_kth_largest_fixtures(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)
        self.assertEqual(kth_largest([9], 1), 9)

    def test_kth_largest_matches_sorted_oracle(self):
        rng = random.Random(11)
        for _ in range(30):
            values = [rng.randint(-20, 20) for _ in range(rng.randint(1, 20))]
            k = rng.randint(1, len(values))
            self.assertEqual(kth_largest(values, k), sorted(values, reverse=True)[k - 1])

    def test_kth_largest_rejects_invalid_k(self):
        with self.assertRaises(ValueError):
            kth_largest([1, 2], 0)
        with self.assertRaises(ValueError):
            kth_largest([1, 2], 3)
        with self.assertRaises(ValueError):
            kth_largest([1, 2, 3], 1.5)

    def test_closest_pair_fixture(self):
        distance, a, b = closest_pair([(0, 0), (10, 10), (2, 1), (30, 1)])
        self.assertAlmostEqual(distance, math.sqrt(5))
        self.assertEqual({a, b}, {(0.0, 0.0), (2.0, 1.0)})

    def test_closest_pair_matches_bruteforce_oracle(self):
        rng = random.Random(19)
        for _ in range(25):
            points = [(rng.randint(-15, 15), rng.randint(-15, 15)) for _ in range(10)]
            distance, a, b = closest_pair(points)
            brute = min(
                math.dist(points[i], points[j])
                for i in range(len(points))
                for j in range(i + 1, len(points))
            )
            self.assertAlmostEqual(distance, brute)
            self.assertAlmostEqual(math.dist(a, b), brute)

    def test_closest_pair_rejects_malformed_or_nonfinite_points(self):
        malformed = [
            [(0, 0, 0), (1, 1, 1)],
            [(0,), (1,)],
            [(0, 0), (float("nan"), 1)],
            [(0, 0), (float("inf"), 1)],
        ]
        for points in malformed:
            with self.subTest(points=points), self.assertRaises(ValueError):
                closest_pair(points)


class BacktrackingTests(unittest.TestCase):
    def test_subsets_fixture_order_and_input_copy(self):
        source = ["A", "B"]
        result = subsets(source)
        self.assertEqual(result, [["A", "B"], ["A"], ["B"], []])
        self.assertEqual(source, ["A", "B"])

    def test_subsets_count_and_uniqueness(self):
        result = subsets(range(5))
        self.assertEqual(len(result), 32)
        self.assertEqual(len({tuple(item) for item in result}), 32)

    def test_permutations_fixture_and_input_copy(self):
        source = [1, 2, 3]
        result = permutations(source)
        self.assertEqual(len(result), 6)
        self.assertIn([3, 1, 2], result)
        self.assertEqual(source, [1, 2, 3])

    def test_permutations_are_exact_permutations(self):
        values = [1, 2, 3, 4]
        for result in permutations(values):
            self.assertEqual(sorted(result), values)

    def test_nqueens_rejects_non_integer_n(self):
        with self.assertRaises(ValueError):
            solve_n_queens(4.0)

    def test_nqueens_known_counts(self):
        self.assertEqual(len(solve_n_queens(1)), 1)
        self.assertEqual(len(solve_n_queens(2)), 0)
        self.assertEqual(len(solve_n_queens(3)), 0)
        self.assertEqual(len(solve_n_queens(4)), 2)

    def test_nqueens_solution_validity(self):
        for solution in solve_n_queens(5):
            self.assertEqual(len(solution), 5)
            self.assertEqual(len(set(solution)), 5)
            for row_a in range(5):
                for row_b in range(row_a + 1, 5):
                    col_a, col_b = solution[row_a], solution[row_b]
                    self.assertNotEqual(abs(row_a - row_b), abs(col_a - col_b))


class DynamicProgrammingTests(unittest.TestCase):
    def test_min_cost_path_fixture(self):
        self.assertEqual(min_cost_path([[1, 3, 1], [1, 5, 1], [4, 2, 1]]), 7)

    def test_min_cost_path_single_row_column_and_invalid(self):
        self.assertEqual(min_cost_path([[1, 2, 3]]), 6)
        self.assertEqual(min_cost_path([[1], [2], [3]]), 6)
        with self.assertRaises(ValueError):
            min_cost_path([[1], [1, 2]])

    def test_min_cost_path_rejects_nan_costs(self):
        with self.assertRaises(ValueError):
            min_cost_path([[1, float("nan")], [2, 3]])

    def test_knapsack_rejects_nan_values(self):
        with self.assertRaises(ValueError):
            knapsack_01([1], [float("nan")], 1)

    def test_lis_fixtures(self):
        self.assertEqual(longest_increasing_subsequence_length([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(longest_increasing_subsequence_length([]), 0)
        self.assertEqual(longest_increasing_subsequence_length([2, 2, 2]), 1)
        self.assertEqual(longest_increasing_subsequence_length([1, 2, 3]), 3)

    def test_lis_matches_bruteforce_oracle(self):
        def brute(values):
            best = 0
            for mask in range(1 << len(values)):
                chosen = [values[i] for i in range(len(values)) if mask & (1 << i)]
                if all(a < b for a, b in zip(chosen, chosen[1:])):
                    best = max(best, len(chosen))
            return best

        rng = random.Random(23)
        for _ in range(30):
            values = [rng.randint(0, 10) for _ in range(8)]
            self.assertEqual(longest_increasing_subsequence_length(values), brute(values))

    def test_lps_fixtures(self):
        self.assertEqual(longest_palindromic_subsequence_length("BBABCBCAB"), 7)
        self.assertEqual(longest_palindromic_subsequence_length("bbbab"), 4)
        self.assertEqual(longest_palindromic_subsequence_length("abcd"), 1)
        self.assertEqual(longest_palindromic_subsequence_length(""), 0)

    def test_lps_matches_bruteforce_oracle_on_small_strings(self):
        def brute(text):
            best = 0
            for mask in range(1 << len(text)):
                chosen = "".join(text[i] for i in range(len(text)) if mask & (1 << i))
                if chosen == chosen[::-1]:
                    best = max(best, len(chosen))
            return best

        rng = random.Random(29)
        for _ in range(20):
            text = "".join(rng.choice("ab") for _ in range(8))
            self.assertEqual(longest_palindromic_subsequence_length(text), brute(text))

    def test_knapsack_fixture_and_reconstruction(self):
        best, selected = knapsack_01([10, 20, 30], [60, 100, 120], 50)
        self.assertEqual(best, 220)
        self.assertEqual(selected, [1, 2])
        self.assertEqual(sum([20, 30][i] for i in range(2)), 50)

    def test_knapsack_matches_bruteforce_oracle(self):
        rng = random.Random(31)
        for _ in range(25):
            n = 6
            weights = [rng.randint(1, 7) for _ in range(n)]
            values = [rng.randint(1, 15) for _ in range(n)]
            capacity = 15
            best, selected = knapsack_01(weights, values, capacity)
            brute = max(
                (
                    sum(values[i] for i in range(n) if mask & (1 << i)),
                    mask,
                )
                for mask in range(1 << n)
                if sum(weights[i] for i in range(n) if mask & (1 << i)) <= capacity
            )[0]
            self.assertEqual(best, brute)
            self.assertLessEqual(sum(weights[i] for i in selected), capacity)
            self.assertEqual(sum(values[i] for i in selected), best)

    def test_course_order_fixture_respects_prerequisites(self):
        order = course_order(4, [(1, 0), (2, 0), (3, 1), (3, 2)])
        self.assertIsNotNone(order)
        assert order is not None
        position = {course: index for index, course in enumerate(order)}
        for course, prerequisite in [(1, 0), (2, 0), (3, 1), (3, 2)]:
            self.assertLess(position[prerequisite], position[course])

    def test_course_order_rejects_non_integer_counts_and_ids(self):
        with self.assertRaises(ValueError):
            course_order(2.5, [])
        with self.assertRaises(ValueError):
            course_order(2, [(1.5, 0)])

    def test_course_order_cycle_and_can_finish(self):
        self.assertIsNone(course_order(2, [(0, 1), (1, 0)]))
        self.assertFalse(can_finish_courses(2, [(0, 1), (1, 0)]))
        self.assertTrue(can_finish_courses(2, [(1, 0)]))

    def test_course_order_generated_dags(self):
        rng = random.Random(37)
        for _ in range(20):
            n = 8
            prerequisites = [
                (high, low)
                for low in range(n)
                for high in range(low + 1, n)
                if rng.random() < 0.15
            ]
            order = course_order(n, prerequisites)
            self.assertIsNotNone(order)
            assert order is not None
            pos = {course: i for i, course in enumerate(order)}
            for course, prerequisite in prerequisites:
                self.assertLess(pos[prerequisite], pos[course])


class GraphTests(unittest.TestCase):
    def test_dijkstra_fixture(self):
        graph = [
            [0, 4, 0, 0, 0],
            [4, 0, 2, 6, 0],
            [0, 2, 0, 3, 0],
            [0, 6, 3, 0, 1],
            [0, 0, 0, 1, 0],
        ]
        self.assertEqual(dijkstra_naive(graph, 0), [0, 4, 6, 9, 10])

    def test_dijkstra_disconnected_and_negative_validation(self):
        self.assertTrue(math.isinf(dijkstra_naive([[0, 0], [0, 0]], 0)[1]))
        with self.assertRaises(ValueError):
            dijkstra_naive([[0, -1], [0, 0]], 0)

    def test_prim_fixture(self):
        graph = [
            [0, 2, 0, 6, 0],
            [2, 0, 3, 8, 5],
            [0, 3, 0, 0, 7],
            [6, 8, 0, 0, 9],
            [0, 5, 7, 9, 0],
        ]
        edges = prim_mst(graph)
        self.assertEqual(len(edges), 4)
        self.assertEqual(sum(edge[2] for edge in edges), 16)

    def test_kruskal_fixture(self):
        edges = [
            (0, 1, 10),
            (0, 2, 6),
            (0, 3, 5),
            (1, 3, 15),
            (2, 3, 4),
        ]
        result = kruskal_mst(4, edges)
        self.assertEqual(sum(edge[2] for edge in result), 19)
        self.assertEqual(len(result), 3)

    def test_prim_and_kruskal_agree_on_generated_connected_graphs(self):
        rng = random.Random(41)
        for _ in range(12):
            n = 7
            matrix = [[0] * n for _ in range(n)]
            edge_list = []
            for node in range(1, n):
                parent = rng.randrange(node)
                weight = rng.randint(1, 20)
                matrix[node][parent] = matrix[parent][node] = weight
                edge_list.append((parent, node, weight))
            for u in range(n):
                for v in range(u + 1, n):
                    if matrix[u][v] == 0 and rng.random() < 0.2:
                        weight = rng.randint(1, 20)
                        matrix[u][v] = matrix[v][u] = weight
                        edge_list.append((u, v, weight))
            prim_weight = sum(edge[2] for edge in prim_mst(matrix))
            kruskal_weight = sum(edge[2] for edge in kruskal_mst(n, edge_list))
            self.assertEqual(prim_weight, kruskal_weight)

    def test_edmonds_karp_clrs_network(self):
        capacity = {
            "s": {"v1": 16, "v2": 13},
            "v1": {"v3": 12},
            "v2": {"v1": 4, "v4": 14},
            "v3": {"v2": 9, "t": 20},
            "v4": {"v3": 7, "t": 4},
            "t": {},
        }
        self.assertEqual(edmonds_karp(capacity, "s", "t"), 23)

    def test_edmonds_karp_simple_zero_and_validation(self):
        self.assertEqual(edmonds_karp({"s": {"t": 5}, "t": {}}, "s", "t"), 5)
        self.assertEqual(edmonds_karp({"s": {"a": 4}, "a": {}, "t": {}}, "s", "t"), 0)
        with self.assertRaises(ValueError):
            edmonds_karp({"s": {"t": -1}, "t": {}}, "s", "t")

    def test_edmonds_karp_rejects_nan_capacity(self):
        with self.assertRaises(ValueError):
            edmonds_karp({"s": {"t": float("nan")}, "t": {}}, "s", "t")

    def test_edmonds_karp_rejects_infinite_capacity(self):
        with self.assertRaises(ValueError):
            edmonds_karp({"s": {"t": float("inf")}, "t": {}}, "s", "t")

    def test_kruskal_rejects_nan_edge_weight(self):
        with self.assertRaises(ValueError):
            kruskal_mst(3, [(0, 1, float("nan")), (1, 2, 1)])

    def test_kruskal_rejects_non_integer_vertices_and_endpoints(self):
        with self.assertRaises(ValueError):
            kruskal_mst(2.5, [])
        with self.assertRaises(ValueError):
            kruskal_mst(3, [(0.5, 1, 1)])

    def test_edmonds_karp_conservation_and_min_cut_invariants(self):
        capacity = {
            "s": {"v1": 16, "v2": 13},
            "v1": {"v3": 12},
            "v2": {"v1": 4, "v4": 14},
            "v3": {"v2": 9, "t": 20},
            "v4": {"v3": 7, "t": 4},
            "t": {},
        }
        value, residual, original = _edmonds_karp_impl(capacity, "s", "t")
        nodes = set(original)
        net = {
            u: {
                v: original.get(u, {}).get(v, 0) - residual.get(u, {}).get(v, 0)
                for v in nodes
            }
            for u in nodes
        }

        for node in nodes - {"s", "t"}:
            self.assertEqual(sum(net[node].values()), 0, f"flow conservation failed at {node}")
        self.assertEqual(sum(net["s"].values()), value)
        self.assertEqual(sum(net["t"].values()), -value)
        for u in nodes:
            for v in nodes:
                self.assertLessEqual(net[u][v], original.get(u, {}).get(v, 0))
                self.assertGreaterEqual(residual.get(u, {}).get(v, 0), 0)

        reachable = {"s"}
        changed = True
        while changed:
            changed = False
            for u in list(reachable):
                for v, cap in residual.get(u, {}).items():
                    if cap > 0 and v not in reachable:
                        reachable.add(v)
                        changed = True
        cut_capacity = sum(
            original.get(u, {}).get(v, 0)
            for u in reachable
            for v in nodes - reachable
        )
        self.assertEqual(cut_capacity, value)

    def test_bipartite_matching_fixture_validity(self):
        matching = bipartite_matching({"u1": ["v1", "v2"], "u2": ["v1"], "u3": ["v2"]})
        self.assertEqual(len(matching), 2)
        self.assertEqual(len(set(matching.values())), len(matching))
        for left, right in matching.items():
            self.assertIn(right, {"u1": ["v1", "v2"], "u2": ["v1"], "u3": ["v2"]}[left])

    def test_bipartite_matching_rejects_left_right_identity_collision(self):
        with self.assertRaises(ValueError):
            bipartite_matching({"a": ["b"], "b": ["a"]})

    def test_bipartite_matching_matches_bruteforce_oracle(self):
        rng = random.Random(43)
        for _ in range(15):
            lefts = [f"u{i}" for i in range(3)]
            rights = [f"v{i}" for i in range(4)]
            graph = {
                left: [right for right in rights if rng.random() < 0.45]
                for left in lefts
            }

            def brute(index, used):
                if index == len(lefts):
                    return 0
                best = brute(index + 1, used)
                for right in graph[lefts[index]]:
                    if right not in used:
                        best = max(best, 1 + brute(index + 1, used | {right}))
                return best

            self.assertEqual(len(bipartite_matching(graph)), brute(0, set()))

    def test_stable_matching_fixture(self):
        men = {
            "m1": ["w1", "w2", "w3"],
            "m2": ["w2", "w3", "w1"],
            "m3": ["w3", "w1", "w2"],
        }
        women = {
            "w1": ["m2", "m1", "m3"],
            "w2": ["m1", "m3", "m2"],
            "w3": ["m1", "m2", "m3"],
        }
        result = stable_matching(men, women)
        self.assertEqual(len(result), 3)
        self.assertEqual(set(result), set(men))
        self.assertEqual(set(result.values()), set(women))

    def test_stable_matching_rejects_side_identity_collision(self):
        with self.assertRaises(ValueError):
            stable_matching({"x": ["x"]}, {"x": ["x"]})

    def test_stable_matching_rejects_duplicate_or_incomplete_preferences(self):
        with self.assertRaises(ValueError):
            stable_matching({"m1": ["w1", "w1"]}, {"w1": ["m1"]})
        with self.assertRaises(ValueError):
            stable_matching({"m1": ["w1"]}, {"w1": ["m1", "m1"]})
        with self.assertRaises(ValueError):
            stable_matching({"m1": ["w1"]}, {"w1": []})

    def test_stable_matching_generated_instances_are_stable(self):
        rng = random.Random(47)
        for case in range(15):
            n = 4
            men = [f"m{i}" for i in range(n)]
            women = [f"w{i}" for i in range(n)]
            men_pref = {m: rng.sample(women, n) for m in men}
            women_pref = {w: rng.sample(men, n) for w in women}
            result = stable_matching(men_pref, women_pref)
            woman_partner = {woman: man for man, woman in result.items()}
            man_rank = {m: {w: i for i, w in enumerate(prefs)} for m, prefs in men_pref.items()}
            woman_rank = {w: {m: i for i, m in enumerate(prefs)} for w, prefs in women_pref.items()}
            for man in men:
                for woman in women:
                    if result[man] == woman:
                        continue
                    man_prefers = man_rank[man][woman] < man_rank[man][result[man]]
                    woman_prefers = woman_rank[woman][man] < woman_rank[woman][woman_partner[woman]]
                    self.assertFalse(
                        man_prefers and woman_prefers,
                        f"blocking pair in generated case {case}: {man}/{woman}",
                    )

    def test_dijkstra_and_tsp_reject_non_integer_node_indices(self):
        with self.assertRaises(ValueError):
            dijkstra_naive([[0]], 0.5)
        with self.assertRaises(ValueError):
            tsp_branch_and_bound([[0]], 0.5)

    def test_tsp_fixture_and_repeated_call_purity(self):
        inf = math.inf
        graph = [
            [inf, 4, 2, 5],
            [4, inf, 1, 3],
            [2, 1, inf, 6],
            [5, 3, 6, inf],
        ]
        first = tsp_branch_and_bound(graph)
        second = tsp_branch_and_bound(graph)
        self.assertEqual(first, second)
        self.assertEqual(first[0], 11)
        self.assertEqual(len(first[1]), 5)
        self.assertEqual(first[1][0], first[1][-1])

    def test_tsp_matches_bruteforce_oracle_on_generated_graphs(self):
        rng = random.Random(53)
        for _ in range(10):
            n = 5
            graph = [[math.inf if i == j else 0 for j in range(n)] for i in range(n)]
            for i in range(n):
                for j in range(i + 1, n):
                    weight = rng.randint(1, 20)
                    graph[i][j] = graph[j][i] = weight

            def brute():
                best = math.inf
                for order in itertools.permutations(range(1, n)):
                    path = (0,) + order + (0,)
                    best = min(best, sum(graph[a][b] for a, b in zip(path, path[1:])))
                return best

            cost, path = tsp_branch_and_bound(graph)
            self.assertEqual(cost, brute())
            self.assertEqual(sorted(path[:-1]), list(range(n)))


class GreedyTests(unittest.TestCase):
    def test_huffman_empty_single_and_two_symbols(self):
        self.assertEqual(huffman_codes({}), {})
        self.assertEqual(huffman_codes({"a": 5}), {"a": "0"})
        two = huffman_codes({"a": 1, "b": 2})
        self.assertEqual(len(two), 2)
        self.assertEqual({len(code) for code in two.values()}, {1})

    def test_huffman_known_weighted_length(self):
        frequencies = {"a": 5, "b": 9, "c": 12, "d": 13, "e": 16, "f": 45}
        codes = huffman_codes(frequencies)
        self.assertEqual(weighted_code_length(frequencies, codes), 224)

    def test_huffman_codes_are_prefix_free(self):
        frequencies = {"a": 5, "b": 9, "c": 12, "d": 13, "e": 16, "f": 45}
        codes = list(huffman_codes(frequencies).values())
        for first, second in itertools.permutations(codes, 2):
            self.assertFalse(second.startswith(first))

    def test_huffman_negative_frequency_rejected(self):
        with self.assertRaises(ValueError):
            huffman_codes({"a": -1, "b": 2})

    def test_huffman_and_weighted_length_reject_nan_frequency(self):
        with self.assertRaises(ValueError):
            huffman_codes({"a": float("nan"), "b": 2})
        with self.assertRaises(ValueError):
            weighted_code_length(
                {"a": float("nan"), "b": 2},
                {"a": "0", "b": "1"},
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
