import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sample_utils import add, greet  # noqa: E402


class TestAdd(unittest.TestCase):
    def test_integers(self):
        self.assertEqual(add(1, 2), 3)

    def test_floats_and_negatives(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)
        self.assertEqual(add(-5, 5), 0)

    def test_invalid_input(self):
        for bad in ("1", None, [1], True):
            with self.assertRaises(TypeError):
                add(bad, 1)


class TestGreet(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(greet("DemandFlow"), "Hello, DemandFlow!")

    def test_strips_whitespace(self):
        self.assertEqual(greet("  Bob  "), "Hello, Bob!")

    def test_invalid_input(self):
        for bad in ("", "   ", None, 123):
            with self.assertRaises(ValueError):
                greet(bad)


if __name__ == "__main__":
    unittest.main()
