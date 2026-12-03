import unittest
from average import average

class AverageTests(unittest.TestCase):
    def test_empty(self):
        with self.assertRaisesRegex(ValueError, "at least one"):
            average([])
