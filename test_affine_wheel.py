from random import Random
import unittest
from affine_wheel import hits, allowed, positions


class TestWheel(unittest.TestCase):
    def test_exhaustive(self):
        for a in range(-5, 6):
            for b in range(-3, 4):
                for m in range(1, 17):
                    for r in range(m):
                        self.assertEqual(list(positions(hits(41, a, b, m, r))),
                                         [i for i in range(41) if (a*i+b-r) % m == 0])

    def test_systems(self):
        rng = Random(6833)
        for _ in range(750):
            width = rng.randrange(175)
            rules = [(rng.randrange(-50, 51), rng.randrange(-25, 26),
                      rng.randrange(1, 100), rng.randrange(-5000, 5001))
                     for __ in range(rng.randrange(9))]
            target = [i for i in range(width)
                      if all((a*i+b-r) % m for a,b,m,r in rules)]
            self.assertEqual(list(positions(allowed(width, iter(rules)))), target)

    def test_large(self):
        self.assertEqual(hits(30, 1, 0, 10**100, 8), 256)
        self.assertEqual(hits(30, 1, 0, 10**100, -1), 0)
        self.assertEqual(hits(40001, -4, 0, 12, 0).bit_count(), 13334)

    def test_constant(self):
        self.assertEqual(hits(12, 0, -2, 7, 5), 4095)
        self.assertEqual(hits(12, 0, -2, 7, 6), 0)
        self.assertEqual(hits(0, 0, 0, 1), 0)
        self.assertEqual(allowed(3, []), 7)

    def test_errors(self):
        for args in [(-1, 2, 3, 4), (4, 1, 1, 0), (0, 2, 1, -4)]:
            with self.assertRaises(ValueError):
                hits(*args)
        with self.assertRaises(ValueError):
            list(positions(-1))
        with self.assertRaises(TypeError):
            hits(12, 1.5, 2, 5)


if __name__ == "__main__":
    unittest.main()
