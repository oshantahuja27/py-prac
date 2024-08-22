import random
import tempfile
import unittest
from datetime import date
from itertools import islice
from pathlib import Path

from algos import dp, graphs, recursion, searching, sorting
from basics import classes, errors, generators, loops
from basics.decorators import memo, retry
from mini import ciphers, expenses
from mini.calculator import calc
from mini.hangman import Hangman
from stl import collections_prac, dates, heaps, itertools_prac, json_csv, regex_prac
from structures.bst import Bst
from structures.linked_list import LinkedList
from structures.stack_queue import MinStack, TwoStackQueue, balanced, next_greater
from structures.trie import Trie


class BasicsTest(unittest.TestCase):
    def test_loops(self):
        self.assertEqual(loops.fizzbuzz(15)[-1], "fizzbuzz")
        self.assertEqual(loops.collatz(6), [6, 3, 10, 5, 16, 8, 4, 2, 1])

    def test_classes(self):
        self.assertEqual(classes.Rect.square(3).area(), 9)
        self.assertEqual(classes.Money(1, 60) + classes.Money(0, 50), classes.Money(2, 10))
        with self.assertRaises(ValueError):
            classes.Circle(-1)

    def test_errors(self):
        with self.assertRaises(errors.LowBalance) as caught:
            errors.withdraw(10, 25)
        self.assertEqual(caught.exception.short, 15)

    def test_generators(self):
        self.assertEqual(list(islice(generators.fib(), 7)), [0, 1, 1, 2, 3, 5, 8])
        self.assertEqual(list(generators.flatten([1, [2, [3]]])), [1, 2, 3])

    def test_decorators(self):
        calls = []

        @memo
        def double(n):
            calls.append(n)
            return n * 2

        self.assertEqual((double(4), double(4), calls), (8, 8, [4]))

        @retry(2, KeyError)
        def broken():
            calls.append("x")
            raise KeyError

        with self.assertRaises(KeyError):
            broken()
        self.assertEqual(calls.count("x"), 2)


class StlTest(unittest.TestCase):
    def test_lru(self):
        cache = collections_prac.LruCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.get("a")
        cache.put("c", 3)
        self.assertEqual(list(cache.data), ["a", "c"])

    def test_median(self):
        rng = random.Random(1)
        values, median = [], heaps.RunningMedian()
        for _ in range(51):
            values.append(rng.randint(0, 99))
            median.add(values[-1])
        self.assertEqual(median.median(), sorted(values)[25])

    def test_dates(self):
        friday = date(2024, 7, 5)
        self.assertEqual(dates.next_weekday(friday, 4), date(2024, 7, 12))
        self.assertEqual(dates.next_weekday(friday, 5), date(2024, 7, 6))
        self.assertEqual(dates.days_between("2024-02-28", "2024-03-01"), 2)

    def test_text_tools(self):
        self.assertEqual(regex_prac.mask_digits("1234 5678"), "**** 5678")
        self.assertEqual(regex_prac.snake_case("someLongName"), "some_long_name")
        self.assertEqual(itertools_prac.run_length("aab"), [("a", 2), ("b", 1)])
        self.assertEqual(json_csv.averages(json_csv.read_marks(json_csv.RAW))["raj"], 82)


class StructuresTest(unittest.TestCase):
    def test_linked_list(self):
        items = LinkedList([1, 2, 3])
        items.reverse()
        self.assertEqual(list(items), [3, 2, 1])
        self.assertTrue(items.remove(3))
        self.assertFalse(items.remove(9))
        self.assertEqual((list(items), len(items)), ([2, 1], 2))

    def test_stacks(self):
        self.assertTrue(balanced("a(b[c]{d})"))
        self.assertFalse(balanced(")("))
        self.assertEqual(next_greater([2, 1, 5]), [5, 5, None])
        stack = MinStack()
        for n in (3, 1, 2):
            stack.push(n)
        stack.pop()
        stack.pop()
        self.assertEqual(stack.low(), 3)
        queue = TwoStackQueue()
        queue.put(1)
        queue.put(2)
        self.assertEqual((queue.take(), queue.take()), (1, 2))

    def test_bst_matches_a_set(self):
        rng = random.Random(3)
        tree, want = Bst(), set()
        for _ in range(300):
            n = rng.randint(0, 40)
            if rng.random() < 0.5:
                tree.add(n)
                want.add(n)
            else:
                tree.remove(n)
                want.discard(n)
            self.assertEqual(list(tree), sorted(want))

    def test_trie(self):
        self.assertEqual(Trie(["to", "tea", "ten"]).complete("te"), ["tea", "ten"])


class AlgosTest(unittest.TestCase):
    def test_sorts(self):
        rng = random.Random(5)
        for size in (0, 1, 2, 50):
            nums = [rng.randint(-20, 20) for _ in range(size)]
            for sort in sorting.ALL:
                with self.subTest(sort=sort.__name__, size=size):
                    self.assertEqual(sort(nums), sorted(nums))

    def test_searching(self):
        self.assertEqual(searching.binary([1, 4, 9], 9), 2)
        self.assertEqual(searching.first_at_least([1, 5, 5, 9], 5), 1)
        self.assertEqual(searching.primes(20), [2, 3, 5, 7, 11, 13, 17, 19])
        self.assertEqual(searching.longest_unique("pwwkew"), "wke")

    def test_recursion(self):
        self.assertEqual(len(recursion.hanoi(5)), 31)
        self.assertEqual(len(recursion.queens(6)), 4)
        grid = recursion.read_grid(recursion.SUDOKU)
        self.assertTrue(recursion.solve_sudoku(grid))
        for row in grid + [list(col) for col in zip(*grid)]:
            self.assertEqual(sorted(row), list(range(1, 10)))

    def test_graphs(self):
        self.assertEqual(graphs.dijkstra(graphs.ROADS, "home", "school")[0], 6)
        self.assertIsNone(graphs.dijkstra(graphs.ROADS, "home", "island"))
        with self.assertRaises(ValueError):
            graphs.topo_sort({"a": ["b"], "b": ["a"]})
        self.assertIsNone(graphs.solve_maze("s#e"))

    def test_dp(self):
        self.assertEqual(dp.coin_change([1, 2, 5], 11), 3)
        self.assertIsNone(dp.coin_change([2], 3))
        self.assertEqual(dp.knapsack([(1, 1), (3, 4), (4, 5), (5, 7)], 7), 9)
        self.assertEqual(dp.edit_distance("kitten", "sitting"), 3)
        self.assertEqual(len(dp.lcs("abcbdab", "bdcaba")), 4)


class MiniTest(unittest.TestCase):
    def test_calc(self):
        cases = {"2 + 3 * 4": 14, "(2 + 3) * 4": 20, "2 ^ 3 ^ 2": 512, "-2 ^ 2": -4, "2 * -3": -6, "10 - 4 - 3": 3}
        for text, want in cases.items():
            self.assertEqual(calc(text), want, text)
        for bad in ("2 +", "(1", "1 2", "a"):
            with self.assertRaises(ValueError):
                calc(bad)

    def test_ciphers(self):
        text = "Meet me at the station"
        self.assertEqual(ciphers.crack_caesar(ciphers.caesar(text, 5)), text)
        self.assertEqual(ciphers.vigenere("attackatdawn", "lemon"), "lxfopvefrnhr")

    def test_hangman(self):
        game = Hangman("aba")
        self.assertEqual([game.guess(ch) for ch in "axa"], ["nice", "nope", "already tried that"])
        self.assertEqual((game.lives, game.won, game.shown()), (6, False, "a _ a"))
        game.guess("b")
        self.assertTrue(game.won)

    def test_expenses(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "x.csv"
            expenses.add(20, "food", "tea, snacks", path)
            expenses.add(5.5, "bus", path=path)
            expenses.add(10, "food", path=path)
            rows = expenses.load(path)
            self.assertEqual(rows[0]["note"], "tea, snacks")
            self.assertEqual(expenses.totals(rows), {"food": 30, "bus": 5.5})


if __name__ == "__main__":
    unittest.main()
