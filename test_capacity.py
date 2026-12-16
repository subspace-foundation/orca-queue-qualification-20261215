import unittest
import left
import right


class Capacity(unittest.TestCase):
    def test_combined_limit(self):
        self.assertLessEqual(left.UNITS + right.UNITS, 10)

    def test_left_nonnegative(self):
        self.assertGreaterEqual(left.UNITS, 0)

    def test_right_nonnegative(self):
        self.assertGreaterEqual(right.UNITS, 0)
