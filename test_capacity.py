import unittest
import left
import right


class Capacity(unittest.TestCase):
    def test_combined_limit(self):
        self.assertLessEqual(left.UNITS + right.UNITS, 10)
