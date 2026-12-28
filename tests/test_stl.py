"""PySTL 单元测试（迁移自原 stl.py 中的冒烟测试）。"""

import unittest
from copy import copy, deepcopy

import stl
from stl import Deque, Queue, Stack, String, Vector, algorithm


class VectorTests(unittest.TestCase):
    def test_basic_operations(self):
        v = Vector(3, [])
        v[0].append(1)
        self.assertEqual(list(v), [[1], [], []])
        self.assertEqual(Vector(2, 5), Vector(2, 5))
        self.assertNotEqual(Vector(2, 5), Vector(2, 6))

        v = Vector()
        v.extend([0, 1, 2])
        self.assertIsInstance(v[1:], Vector)
        self.assertEqual(list(v[::-1]), [2, 1, 0])
        v.insert(-1, 99)
        self.assertEqual(list(v), [0, 1, 99, 2])
        del v[1]
        self.assertEqual(list(v), [0, 99, 2])
        v.erase(0, 2)
        self.assertEqual(list(v), [2])

    def test_self_extend(self):
        v = Vector()
        v.extend([1, 2, 3])
        v.extend(v)
        self.assertEqual(list(v), [1, 2, 3, 1, 2, 3])


class AdapterTests(unittest.TestCase):
    def test_order_and_equality(self):
        s = Stack()
        q = Queue()
        d = Deque()
        for i in range(3):
            s.push(i)
            q.push(i)
            d.push_front(i)
        self.assertEqual(list(s), [0, 1, 2])
        self.assertEqual(s.top(), 2)
        self.assertEqual(s.pop(), 2)
        self.assertEqual(list(q), [0, 1, 2])
        self.assertEqual(q.pop(), 0)
        self.assertEqual(q.front(), 1)
        self.assertEqual(list(d), [2, 1, 0])
        self.assertEqual(d.pop_back(), 0)
        self.assertEqual(d.pop_front(), 2)

        q2 = Queue()
        for i in (1, 2):
            q2.push(i)
        self.assertEqual(q, q2)
        q.push(10)
        self.assertNotEqual(q, q2)


class StringTests(unittest.TestCase):
    def test_slice_and_edit(self):
        st = String("hello")
        self.assertIsInstance(st[1:4], String)
        self.assertEqual(st[1:4], "ell")
        self.assertEqual(st[-1], "o")
        self.assertEqual(st.find("ell"), 1)
        self.assertEqual(st.find("", len(st) + 1), -1)
        self.assertEqual(st.find("ell", -4), 1)
        st[1:4] = "i"
        self.assertEqual(str(st), "hio")
        st.insert(-1, "!")
        self.assertEqual(str(st), "hi!o")
        del st[2]
        self.assertEqual(str(st), "hio")
        st.erase(1)
        self.assertEqual(str(st), "ho")
        st.append(String("!"))
        st += "?"
        self.assertEqual(st, "ho!?")
        self.assertIn("ho", st)
        self.assertEqual(st.substr(-2), "!?")
        self.assertEqual(st.substr(1, 2), "o!")
        self.assertEqual(st.substr(1, -1), "")
        self.assertEqual(st.find("!"), 2)

    def test_cache_invalidation_and_self_append(self):
        st = String("abcdef")
        self.assertEqual(st.find("cd"), 2)
        st[0] = "A"
        self.assertEqual(str(st), "Abcdef")
        del st[0]
        self.assertEqual(str(st), "bcdef")
        st.push_back("g")
        self.assertEqual(st.find("fg"), 4)
        self.assertEqual(str(st), "bcdefg")
        st.pop_back()
        self.assertEqual(str(st), "bcdef")
        self.assertEqual(st.find("fg"), -1)
        st.insert(0, "X")
        self.assertEqual(str(st), "Xbcdef")
        st.erase(0, 2)
        self.assertEqual(str(st), "cdef")
        st.clear()
        self.assertEqual(str(st), "")
        self.assertEqual(st.find(""), 0)

        st = String("ab")
        _ = str(st)
        st.append(st)
        self.assertEqual(str(st), "abab")
        st.insert(0, st)
        self.assertEqual(str(st), "abababab")

    def test_index(self):
        st = String("abcabc")
        self.assertEqual(st.index("bc"), 1)
        self.assertEqual(st.index("bc", 2), 4)
        self.assertEqual(st.index(String("bc"), -3), 4)
        self.assertEqual(st.index("bc", -6, 3), 1)
        with self.assertRaises(ValueError):
            st.index("bc", 2, 4)
        st[0] = "z"
        self.assertEqual(str(st), "zbcabc")
        self.assertEqual(st.index("z"), 0)


class CopyTests(unittest.TestCase):
    def test_shallow_copy(self):
        v = Vector()
        v.extend([1, 2])
        vc = copy(v)
        vc.push_back(3)
        self.assertEqual(list(v), [1, 2])
        self.assertEqual(list(vc), [1, 2, 3])

        st_s = Stack()
        st_s.push(1)
        st_c = copy(st_s)
        st_c.push(2)
        self.assertEqual(list(st_s), [1])
        self.assertEqual(list(st_c), [1, 2])

        q = Queue()
        q.push(1)
        qc = copy(q)
        qc.push(2)
        self.assertEqual(list(q), [1])
        self.assertEqual(list(qc), [1, 2])

        d = Deque()
        d.push_back(1)
        dc = copy(d)
        dc.push_front(0)
        self.assertEqual(list(d), [1])
        self.assertEqual(list(dc), [0, 1])

        st = String("hello")
        self.assertEqual(st.find("ll"), 2)
        stc = copy(st)
        stc.push_back("!")
        self.assertEqual(len(st), 5)
        self.assertEqual(str(st), "hello")
        self.assertEqual(list(st), list("hello"))
        self.assertEqual(len(stc), 6)
        self.assertEqual(str(stc), "hello!")
        self.assertEqual(stc, "hello!")


class AlgorithmTests(unittest.TestCase):
    def test_string_algorithms_and_cache(self):
        st = String("banana")
        self.assertEqual(str(st), "banana")
        st.sort()
        self.assertEqual(str(st), "aaabnn")
        self.assertEqual(list(st), list("aaabnn"))

        st = String("aabbc")
        _ = str(st)
        self.assertEqual(algorithm.lower_bound(st, "b"), 2)
        self.assertEqual(algorithm.upper_bound(st, String("b")), 4)
        lo, hi = algorithm.equal_range(st, "b")
        self.assertEqual((lo, hi), (2, 4))
        self.assertEqual(st[lo:hi], "bb")
        self.assertEqual(algorithm.count(st, String("b")), 2)
        self.assertEqual(algorithm.count(st, "a"), 2)
        self.assertEqual(algorithm.count(st, "ab"), 0)
        self.assertEqual(algorithm.count(st, String("ab")), 0)
        self.assertEqual(algorithm.count(st, 123), 0)
        self.assertEqual(str(st), "aabbc")

        st.reverse()
        self.assertEqual(str(st), "cbbaa")
        self.assertEqual(st.front(), "c")
        self.assertEqual(st.back(), "a")

        st = String("aab")
        _ = str(st)
        self.assertTrue(algorithm.next_permutation(st))
        self.assertEqual(str(st), "aba")
        self.assertTrue(algorithm.next_permutation(st))
        self.assertEqual(str(st), "baa")
        self.assertFalse(algorithm.next_permutation(st))
        self.assertEqual(str(st), "aab")
        self.assertFalse(algorithm.prev_permutation(st))
        self.assertEqual(str(st), "baa")
        self.assertTrue(algorithm.prev_permutation(st))
        self.assertEqual(str(st), "aba")

    def test_vector_and_list_algorithms(self):
        v = Vector()
        v.extend([3, 1, 2, 1])
        v.sort()
        self.assertEqual(list(v), [1, 1, 2, 3])
        self.assertEqual(algorithm.lower_bound(v, 1), 0)
        self.assertEqual(algorithm.upper_bound(v, 1), 2)
        self.assertEqual(algorithm.equal_range(v, 1), (0, 2))
        self.assertEqual(algorithm.count(v, 1), 2)
        self.assertEqual(algorithm.count(v, String("1")), 0)
        v.reverse()
        self.assertEqual(list(v), [3, 2, 1, 1])
        self.assertFalse(algorithm.next_permutation(v))
        self.assertEqual(list(v), [1, 1, 2, 3])
        self.assertTrue(algorithm.next_permutation(v))
        self.assertEqual(list(v), [1, 1, 3, 2])

        lst = [1, 2]
        self.assertTrue(algorithm.next_permutation(lst))
        self.assertEqual(lst, [2, 1])
        self.assertFalse(algorithm.next_permutation(lst))
        self.assertEqual(lst, [1, 2])
        self.assertFalse(algorithm.prev_permutation(lst))
        self.assertEqual(lst, [2, 1])
        self.assertTrue(algorithm.prev_permutation(lst))
        self.assertEqual(lst, [1, 2])
        self.assertEqual(algorithm.lower_bound(["a", "b"], String("b")), 1)

        vs = Vector()
        vs.extend([String("b"), String("a")])
        vs.sort()
        self.assertEqual(list(vs), [String("a"), String("b")])
        self.assertEqual(algorithm.lower_bound(vs, String("b")), 1)
        self.assertEqual(algorithm.count(vs, "b"), 1)

    def test_count_containers(self):
        self.assertEqual(algorithm.count(String("banana"), "a"), 3)

        d = Deque()
        for x in [1, 2, 1]:
            d.push_back(x)
        self.assertEqual(algorithm.count(d, 1), 2)

        self.assertEqual(algorithm.count("abab", "a"), 2)
        self.assertEqual(algorithm.count("abab", "ab"), 0)
        self.assertEqual(algorithm.count("abc", ""), 0)
        self.assertEqual(algorithm.count("aba", String("a")), 2)
        self.assertEqual(algorithm.count({1, 2, 3}, 2), 1)
        self.assertEqual(algorithm.count((x for x in [1, 2, 1]), 1), 2)


class ExportTests(unittest.TestCase):
    def test_public_api(self):
        self.assertEqual(stl.__version__, "1.0")
        namespace = {}
        exec("from stl import *", namespace)
        exported = {name for name in namespace if not name.startswith("__")}
        self.assertEqual(exported, {"Vector", "Stack", "Queue", "Deque", "String"})


class ProtocolTests(unittest.TestCase):
    def test_iterable_construction(self):
        self.assertEqual(list(Vector([1, 2, 3])), [1, 2, 3])
        self.assertEqual(list(Vector(x * 2 for x in range(3))), [0, 2, 4])
        self.assertEqual(list(Vector(Vector([4, 5]))), [4, 5])
        self.assertEqual(list(Vector(3)), [0, 0, 0])
        v_nested = Vector(3, [])
        v_nested[0].append(1)
        self.assertEqual(list(v_nested), [[1], [], []])
        with self.assertRaises(ValueError):
            Vector(-1)

        self.assertEqual(list(Deque([1, 2, 3])), [1, 2, 3])
        self.assertEqual(list(Deque()), [])
        s = Stack([1, 2, 3])
        self.assertEqual(s.top(), 3)
        self.assertEqual(list(s), [1, 2, 3])
        self.assertEqual(list(Stack()), [])
        q = Queue((i for i in (7, 8)))
        self.assertEqual(q.front(), 7)
        self.assertEqual(q.back(), 8)
        self.assertEqual(list(Queue()), [])

    def test_contains_and_reversed(self):
        for c in (Vector([1, 2]), Deque([1, 2]), Stack([1, 2]), Queue([1, 2])):
            self.assertIn(1, c)
            self.assertNotIn(3, c)
            self.assertEqual(list(reversed(c)), [2, 1])
        st = String("abc")
        self.assertIn("b", st)
        self.assertEqual(list(reversed(st)), ["c", "b", "a"])

    def test_deepcopy(self):
        v = Vector([[1], [2]])
        vc = deepcopy(v)
        vc[0].append(9)
        self.assertEqual(list(v), [[1], [2]])
        self.assertEqual(list(vc), [[1, 9], [2]])

        cyc = Vector()
        cyc.push_back(cyc)
        cyc_c = deepcopy(cyc)
        self.assertIs(cyc_c[0], cyc_c)
        self.assertIsNot(cyc_c, cyc)

        for original in (Deque([[1]]), Stack([[1]]), Queue([[1]])):
            copied = deepcopy(original)
            copied.at(0).append(2)
            self.assertEqual(original.at(0), [1])
            self.assertEqual(copied.at(0), [1, 2])

        st = String("hello")
        _ = str(st)
        stc = deepcopy(st)
        stc[0] = "H"
        self.assertEqual(str(st), "hello")
        self.assertEqual(str(stc), "Hello")

    def test_at_strict_bounds(self):
        for c in (Vector([10, 20]), Deque([10, 20]), Stack([10, 20]), Queue([10, 20])):
            self.assertEqual(c.at(0), 10)
            self.assertEqual(c.at(1), 20)
            with self.assertRaises(IndexError):
                c.at(-1)
            with self.assertRaises(IndexError):
                c.at(2)
        st = String("ab")
        self.assertEqual(st.at(1), "b")
        with self.assertRaises(IndexError):
            st.at(-1)
        with self.assertRaises(IndexError):
            st.at(2)

    def test_swap(self):
        for a, b, expected_a, expected_b in (
            (Vector([1, 2]), Vector([3]), [3], [1, 2]),
            (Deque([1, 2]), Deque([3]), [3], [1, 2]),
            (Stack([1, 2]), Stack([3]), [3], [1, 2]),
            (Queue([1, 2]), Queue([3]), [3], [1, 2]),
        ):
            a.swap(b)
            self.assertEqual(list(a), expected_a)
            self.assertEqual(list(b), expected_b)
            with self.assertRaises(TypeError):
                a.swap(String("x"))

        s1, s2 = String("abc"), String("xyz")
        _ = str(s1)
        _ = str(s2)
        s1.swap(s2)
        self.assertEqual(str(s1), "xyz")
        self.assertEqual(str(s2), "abc")
        s1[0] = "X"
        self.assertEqual(str(s1), "Xyz")
        self.assertEqual(str(s2), "abc")
        with self.assertRaises(TypeError):
            s1.swap("not a String")

    def test_resize(self):
        v = Vector([1, 2, 3])
        v.resize(5, [9])
        v[3].append(8)
        self.assertEqual(list(v), [1, 2, 3, [9, 8], [9]])
        v.resize(2)
        self.assertEqual(list(v), [1, 2])
        v.resize(3)
        self.assertEqual(list(v), [1, 2, 0])
        with self.assertRaises(ValueError):
            v.resize(-1)

        d = Deque([1, 2, 3])
        d.resize(1)
        self.assertEqual(list(d), [1])
        d.resize(3, 7)
        self.assertEqual(list(d), [1, 7, 7])
        with self.assertRaises(ValueError):
            d.resize(-1)

        st = String("abcd")
        _ = str(st)
        st.resize(2)
        self.assertEqual(str(st), "ab")
        st.resize(4, "x")
        self.assertEqual(str(st), "abxx")
        st.resize(5)
        self.assertEqual(str(st), "abxx\x00")
        with self.assertRaises(ValueError):
            st.resize(3, "xy")
        with self.assertRaises(ValueError):
            st.resize(-1)


if __name__ == "__main__":
    unittest.main()
