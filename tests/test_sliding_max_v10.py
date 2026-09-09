import unittest
from modules.sliding_max_v10 import window_sums


class TestSlidingMaxV10(unittest.TestCase):
    def test_behavior(self):
        assert window_sums([1, 2, 3, 4], 2) == [3, 5, 7]


if __name__ == "__main__":
    unittest.main()
