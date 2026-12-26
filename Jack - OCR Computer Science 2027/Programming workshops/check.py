"""Run with python3 -B check.py [--solutions] [TestName]."""
import sys
import unittest
from itertools import product

if '--solutions' in sys.argv:
    sys.argv.remove('--solutions')
    from solutions import practice as p
else:
    import practice as p


class Basics(unittest.TestCase):
    def test_count(self):
        self.assertEqual(p.count_open([-1, 0, 3, 4, 3], 3), 3)
        self.assertEqual(p.count_open([], 2), 0)

    def test_steps(self):
        for n in range(10):
            self.assertEqual(p.steps(n), sum(range(n+1)))

    def test_pass(self):
        a, b = p.ReturnPass(3), p.ReturnPass(0)
        self.assertEqual([a.cost(4), b.cost(4), a.cost(0)], [11, 8, 3])

    def test_pick(self):
        for weights in ([], [4, 3, 2], [2, 2, 4], [5, 2, 1, 3]):
            for target in range(13):
                choices = ([w for w, use in zip(weights, flags) if use]
                           for flags in product([True, False], repeat=len(weights)))
                expected = next((a for a in choices if sum(a) == target), None)
                self.assertEqual(p.pick(weights[:], target), expected, (weights, target))


class Search(unittest.TestCase):
    def test_linear(self):
        self.assertEqual(p.linear([2, 1, 2], 2), 0)
        self.assertEqual(p.linear([3, 1], 1), 1)
        self.assertEqual(p.linear([1], 0), -1)
        self.assertEqual(p.linear([], 1), -1)

    def test_binary(self):
        for n in range(17):
            a = list(range(0, 2*n, 2))
            for x in range(-1, 2*n+1):
                self.assertEqual(p.binary(a, x), a.index(x) if x in a else -1, (a, x))


class Sort(unittest.TestCase):
    def check_order(self, sort, inplace):
        for n in range(6):
            for values in product([-1, 0, 1], repeat=n):
                a = list(values)
                result = sort(a)
                if inplace:
                    self.assertIsNone(result)
                    self.assertEqual(a, sorted(values), values)
                else:
                    self.assertEqual(a, list(values))
                    self.assertIsNot(result, a)
                    self.assertEqual(result, sorted(values), values)

    def test_bubble(self):
        self.check_order(p.bubble, True)

    def test_insertion(self):
        self.check_order(p.insertion, True)

    def test_merge(self):
        self.check_order(p.merge_sort, False)

    def test_quick(self):
        self.check_order(p.quick, False)


class Structures(unittest.TestCase):
    def test_buffer(self):
        for size in (1, 3):
            for operations in product('ASQ', repeat=6):
                b, model = p.Buffer(size), []
                for i, op in enumerate(operations):
                    if op == 'A':
                        self.assertIs(b.add(i), len(model) < size, operations)
                        if len(model) < size:
                            model.append(i)
                    else:
                        expected = model.pop(-1 if op == 'S' else 0) if model else None
                        self.assertEqual(b.take(op == 'S'), expected, operations)

    def test_links(self):
        a = p.prepend(None, 2)
        b = p.prepend(a, 1)
        c = p.prepend(b, 2)
        self.assertEqual([c.value, b.value, a.value], [2, 1, 2])
        self.assertIs(p.locate(c, 2), c)
        self.assertIs(p.locate(c, 1), b)
        self.assertIsNone(p.locate(c, 9))
        self.assertIs(p.unlink(c, 1), c)
        self.assertIs(c.following, a)
        self.assertIs(p.unlink(c, 2), a)
        self.assertIs(p.unlink(a, 9), a)
        self.assertIsNone(p.unlink(a, 2))
        self.assertIsNone(p.unlink(None, 7))

    def test_tree(self):
        root = None
        for x in [5, 2, 8, 7, 9, 1, 2]:
            root = p.insert(root, x)
        self.assertEqual(p.breadth(root), [5, 2, 8, 1, 7, 9])
        self.assertEqual(p.post(root), [1, 2, 7, 9, 8, 5])
        for x, expected in [(5,[7,2,8,1,9]), (2,[7,1,8,9]), (9,[7,1,8]),
                            (4,[7,1,8]), (8,[7,1]), (7,[1]), (1,[])]:
            root = p.remove(root, x)
            self.assertEqual(p.breadth(root), expected, x)
        self.assertIsNone(root)
        self.assertEqual(p.post(None), [])


class Paths(unittest.TestCase):
    def test_estimate(self):
        self.assertEqual(p.estimate(3, 0, 1, 4), 6)
        self.assertEqual(p.estimate(1, 1, 1, 1), 0)

    def test_route(self):
        graph = dict(S=dict(B=2, A=2, G=9), A=dict(G=5), B=dict(C=0),
                     C=dict(B=0, G=2), G={})
        zero = dict.fromkeys(graph, 0)
        h = dict(S=4, A=5, B=2, C=2, G=0)
        self.assertEqual(p.route(graph,'S','G',zero), (4,list('SABCG')))
        self.assertEqual(p.route(graph,'S','G',h), (4,list('SBCG')))
        self.assertEqual(p.route(graph,'G','S',zero), (None,['G']))
        self.assertEqual(p.route(graph,'S','S',zero), (0,['S']))


if __name__ == '__main__':
    unittest.main(verbosity=2)
