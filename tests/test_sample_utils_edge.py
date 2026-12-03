"""需求 #19 / 任务 #44：sample_utils 边界与异常场景补充用例。"""
import math
import os
import sys
import unittest
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sample_utils import add, greet  # noqa: E402


class TestAddEdgeCases(unittest.TestCase):
    def test_invalid_second_argument(self):
        for bad in ("1", None, [1], {}, False, True):
            with self.subTest(bad=bad), self.assertRaises(TypeError):
                add(1, bad)

    def test_both_arguments_invalid(self):
        with self.assertRaises(TypeError):
            add("a", "b")

    def test_bool_false_rejected(self):
        with self.assertRaises(TypeError):
            add(False, 0)

    def test_unsupported_numeric_types_rejected(self):
        for bad in (1 + 2j, Decimal("1.5")):
            with self.subTest(bad=bad), self.assertRaises(TypeError):
                add(bad, 1)

    def test_error_message_contains_type_name(self):
        with self.assertRaises(TypeError) as ctx:
            add(None, 1)
        self.assertIn("NoneType", str(ctx.exception))

    def test_zero_and_mixed_types(self):
        self.assertEqual(add(0, 0), 0)
        result = add(1, 2.5)
        self.assertEqual(result, 3.5)
        self.assertIsInstance(result, float)
        self.assertIsInstance(add(1, 2), int)

    def test_large_integers_no_overflow(self):
        big = 10 ** 30
        self.assertEqual(add(big, big), 2 * 10 ** 30)

    def test_infinity_and_nan(self):
        self.assertEqual(add(float("inf"), 1), float("inf"))
        self.assertTrue(math.isnan(add(float("inf"), float("-inf"))))
        self.assertTrue(math.isnan(add(float("nan"), 1)))


class TestGreetEdgeCases(unittest.TestCase):
    def test_tab_and_newline_only_rejected(self):
        for bad in ("\t", "\n", " \t\r\n "):
            with self.subTest(bad=repr(bad)), self.assertRaises(ValueError):
                greet(bad)

    def test_non_string_types_rejected(self):
        for bad in (b"Bob", ["Bob"], 0, False, 1.5):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                greet(bad)

    def test_strips_tab_and_newline(self):
        self.assertEqual(greet("\tAlice\n"), "Hello, Alice!")

    def test_inner_whitespace_preserved(self):
        self.assertEqual(greet("  John Smith  "), "Hello, John Smith!")

    def test_unicode_name(self):
        self.assertEqual(greet("张三"), "Hello, 张三!")

    def test_single_character(self):
        self.assertEqual(greet("A"), "Hello, A!")

    def test_error_message_does_not_echo_input(self):
        secret = "   "
        with self.assertRaises(ValueError) as ctx:
            greet(secret)
        self.assertEqual(str(ctx.exception), "name 必须是非空字符串")


if __name__ == "__main__":
    unittest.main()
