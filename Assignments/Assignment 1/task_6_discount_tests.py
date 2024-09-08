'''
Unit tests for task 6 of assignment 1.

Reminder, the method you are testing is:
    calculate_discount(age)
Data types and descriptions are provided in the assignment specification.

You can assume that the calculate_discount method is already imported into this python module,
so you can call "calculate_discount" directly.

Author: Aw Shen Yang
Student ID: 33520089
'''

import unittest

class TestCalculateDiscount(unittest.TestCase):
    
    def test_minimum_zero_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests the minimum boundary of the 0% discount range (age 0).
        """
        self.assertEqual(calculate_discount(0), 0)

    def test_outside_minimum_zero_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests a value just below the 0% discount range (age -1).
        """
        self.assertEqual(calculate_discount(-1), "ERROR")
    
    def test_zero_percent_discount(self):
        """
        Test related to Equivalence Partitioning.
        - Tests a typical value within the 0% discount range (age 30).
        """
        self.assertEqual(calculate_discount(30), 0)
    
    def test_zero_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests the upper boundary of the 0% discount range (age 50).
        """
        self.assertEqual(calculate_discount(50), 0)
    
    def test_outside_zero_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests a value just above the 0% discount range (age 51).
        """
        self.assertEqual(calculate_discount(51), 10)

    def test_ten_percent_discount(self):
        """
        Test related to Equivalence Partitioning.
        - Tests a typical value within the 10% discount range (age 55).
        """
        self.assertEqual(calculate_discount(55), 10)

    def test_ten_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests the upper boundary of the 10% discount range (age 64).
        """
        self.assertEqual(calculate_discount(64), 10)
    
    def test_outside_ten_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests a value just above the 10% discount range (age 65).
        """
        self.assertEqual(calculate_discount(65), 15)
    
    def test_fifteen_percent_discount(self):
        """
        Test related to Equivalence Partitioning.
        - Tests a typical value within the 15% discount range (age 75).
        """
        self.assertEqual(calculate_discount(75), 15)
    
    def test_fifteen_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests the upper boundary of the 15% discount range (age 89).
        """
        self.assertEqual(calculate_discount(89), 15)
    
    def test_outside_fifteen_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests a value just above the 15% discount range (age 90).
        """
        self.assertEqual(calculate_discount(90), 100)
    
    def test_hundred_percent_discount(self):
        """
        Test related to Equivalence Partitioning.
        - Tests a typical value within the 100% discount range (age 95).
        """
        self.assertEqual(calculate_discount(95), 100)
    
    def test_maximum_hundred_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests the upper boundary of the 100% discount range (age 150).
        """
        self.assertEqual(calculate_discount(150), 100)
    
    def test_outside_maximum_hundred_percent_discount_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests a value just above the 100% discount range (age 151).
        """
        self.assertEqual(calculate_discount(151), "ERROR")

    def test_invalid_low_age(self):
        """
        Test related to Equivalence Partitioning.
        - Tests an invalid age value below the range (age -10).
        """
        self.assertEqual(calculate_discount(-10), "ERROR")

    def test_invalid_high_age(self):
        """
        Test related to Equivalence Partitioning.
        - Tests an invalid age value above the range (age 200).
        """
        self.assertEqual(calculate_discount(200), "ERROR")
