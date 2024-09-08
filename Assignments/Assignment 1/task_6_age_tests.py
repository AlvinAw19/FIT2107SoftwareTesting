'''
Unit tests for task 6 of assignment 1.

Reminder, the method you are testing is:
    type_of_patron(age)
Data types and descriptions are provided in the assignment specification.

You can assume that the type_of_patron method is already imported into this python module,
so you can call "type_of_patron" directly.

Author: Aw Shen Yang
Student ID: 33520089
'''
import unittest

class TestTypeOfPatron(unittest.TestCase):
    """
    Test cases for the type_of_patron function using equivalence partitioning and boundary value analysis.
    """

    def test_minimum_minor_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests the lower boundary of the 'Minor' category (age 0).
        """
        self.assertEqual(type_of_patron(0), "Minor")

    def test_outside_minimum_minor_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests an invalid age below the lower boundary (age -1).
        """
        self.assertEqual(type_of_patron(-1), "ERROR")

    def test_minor(self):
        """
        Test related to Equivalence Partitioning.
        - Tests a typical age within the 'Minor' category (age 10).
        """
        self.assertEqual(type_of_patron(10), "Minor")

    def test_minor_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests the upper boundary of the 'Minor' category (age 17).
        """
        self.assertEqual(type_of_patron(17), "Minor")

    def test_outside_minor_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests an age just outside the 'Minor' category (age 18).
        """
        self.assertEqual(type_of_patron(18), "Adult")

    def test_adult(self):
        """
        Test related to Equivalence Partitioning.
        - Tests a typical age within the 'Adult' category (age 30).
        """
        self.assertEqual(type_of_patron(30), "Adult")

    def test_adult_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests the upper boundary of the 'Adult' category (age 89).
        """
        self.assertEqual(type_of_patron(89), "Adult")

    def test_outside_adult_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests an age just outside the 'Adult' category (age 90).
        """
        self.assertEqual(type_of_patron(90), "Elderly")
    
    def test_elderly(self):
        """
        Test related to Equivalence Partitioning.
        - Tests a typical age within the 'Elderly' category (age 95).
        """
        self.assertEqual(type_of_patron(95), "Elderly")

    def test_maximum_elderly_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests the upper boundary of the valid age range (age 150).
        """
        self.assertEqual(type_of_patron(150), "Elderly")

    def test_outside_maximum_elderly_boundary(self):
        """
        Test related to Boundary Value Analysis.
        - Tests an age above the highest reasonable age (age 151).
        """
        self.assertEqual(type_of_patron(151), "ERROR")

    def test_invalid_high(self):
        """
        Test related to Equivalence Partitioning.
        - Tests an age far above the reasonable limit (age 200).
        """
        self.assertEqual(type_of_patron(200), "ERROR")

    def test_invalid_low(self):
        """
        Test related to Equivalence Partitioning.
        - Tests an age far below the reasonable limit (age -10).
        """
        self.assertEqual(type_of_patron(-10), "ERROR")
