"""Tests for label_parser.parse_labels."""

import unittest

from label_parser import parse_labels


class ParseLabelsTests(unittest.TestCase):
    def test_issue_example(self):
        self.assertEqual(
            parse_labels(" urgent , BUG, ,urgent, bug, help "),
            ["urgent", "BUG", "help"],
        )

    def test_only_separators_returns_empty_list(self):
        self.assertEqual(parse_labels(" , "), [])

    def test_empty_string_returns_empty_list(self):
        self.assertEqual(parse_labels(""), [])

    def test_single_label_is_trimmed(self):
        self.assertEqual(parse_labels("  urgent  "), ["urgent"])

    def test_order_and_first_spelling_preserved(self):
        self.assertEqual(
            parse_labels("Beta, alpha, beta, ALPHA, gamma"),
            ["Beta", "alpha", "gamma"],
        )


if __name__ == "__main__":
    unittest.main()
