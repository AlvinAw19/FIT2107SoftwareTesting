import unittest

from src.my_code import *

class TestMyCode(unittest.TestCase):
    def test_base_minimum(self):
        data = [1, 2, 3, 4, 5]
        self.assertEqual(1, minimum(data))
