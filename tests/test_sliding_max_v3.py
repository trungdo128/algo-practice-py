import unittest
from modules.sliding_max_v3 import window_sums


class TestSlidingMaxV3(unittest.TestCase):
    def test_behavior(self):
        assert window_sums([1, 2, 3, 4], 2) == [3, 5, 7]


if __name__ == "__main__":
    unittest.main()
