import unittest

from src.statistics import *

class TestStatistics(unittest.TestCase):
    def test_something(self):
        self.assertTrue(True)

    def test_sum(self):
        data = [1, 2, 3, 4, 5]
        sum_value = sum(data)
        self.assertEqual(15, sum_value)

    def test_mean(self):
        data = [1, 2, 3, 4, 5]
        mean_value = mean(data)
        self.assertEqual(3, mean_value)

    def test_minimum(self):
        data = [-100, 2, 3, 4, 5]
        minimum_value = minimum(data)
        self.assertEqual(-100, minimum_value)

    def test_maximum(self):
        data = [1, 2, 3, 4, 5]
        maximum_value = maximum(data)
        self.assertEqual(5, maximum_value)