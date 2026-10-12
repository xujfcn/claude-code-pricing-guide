import unittest
from starter import average, parse_limit, unique_in_order
class Acceptance(unittest.TestCase):
    def test_average(self):
        self.assertIsNone(average([])); self.assertEqual(average([1, 3]), 2); self.assertEqual(average([-2, 2]), 0)
    def test_parse_limit(self):
        for text, expected in [("1", 1), ("100", 100), (" 42 ", 42)]: self.assertEqual(parse_limit(text), expected)
        for text in ["0", "101", "1.5", "", "x", True, 42, None]:
            with self.assertRaises(ValueError): parse_limit(text)
    def test_unique(self):
        self.assertEqual(unique_in_order([]), []); self.assertEqual(unique_in_order(["b","a","b"]), ["b","a"]); self.assertEqual(unique_in_order([2,1,2]), [2,1])
if __name__ == "__main__": unittest.main()
