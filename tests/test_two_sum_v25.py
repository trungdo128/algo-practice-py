import unittest
from modules.two_sum_v25 import two_sum_indices


class TestTwoSumV25(unittest.TestCase):
    def test_behavior(self):
        assert two_sum_indices([2, 7, 11, 15], 9) == (0, 1)


if __name__ == "__main__":
    unittest.main()
