import unittest
from unittest import mock

import src.user_input as user_input

class TestUserInput(unittest.TestCase):
    def test_int_int(self):
        """
        Test that a string representing an integer is correctly identified as an integer.
        """
        self.assertTrue(user_input.is_int('33520089'))

    def test_int_float(self):
        """
        Test that a string representing a float is not identified as an integer.
        """
        self.assertFalse(user_input.is_int('21.07'))

    def test_float_float(self):
        """
        Test that a string representing a float is correctly identified as a float.
        """
        self.assertTrue(user_input.is_float('21.07'))

    def test_float_str(self):
        """
        Test that a string representing an integer is not identified as a float.
        """
        self.assertFalse(user_input.is_float('Aw'))

    @mock.patch('builtins.input')
    def test_read_str(self, inp):
        """
        Test that the read_string function correctly reads a string input.
        """
        inp.return_value = 'Aw Shen Yang'
        self.assertEqual('Aw Shen Yang', user_input.read_string(''))

    @mock.patch('src.user_input.read_string')
    def test_read_int_int(self, readstr):
        """
        Test that the read_integer function correctly reads a string representing an integer.
        """
        readstr.return_value = '33520089'
        self.assertEqual(33520089, user_input.read_integer(''))
    
    @mock.patch('src.user_input.read_string')
    def test_read_str_int(self, readstr):
        """
        Test that the read_integer function correctly reads a string representing an integer after an invalid input.
        """
        readstr.side_effect = ['Aw Shen Yang', '33520089']
        self.assertEqual(33520089, user_input.read_integer(''))

    @mock.patch('src.user_input.read_string')
    def test_read_float_float(self, readstr):
        """
        Test that the read_float function correctly reads a string representing a float.
        """
        readstr.return_value = '21.07'
        self.assertEqual(21.07, user_input.read_float(''))
    
    @mock.patch('src.user_input.read_string')
    def test_read_str_float(self, readstr):
        """
        Test that the read_float function correctly reads a string representing a float after an invalid input.
        """
        readstr.side_effect = ['Aw Shen Yang', '21.07']
        self.assertEqual(21.07, user_input.read_float(''))

    @mock.patch('src.user_input.read_string')
    def test_read_int_in_range(self, readstr):
        """
        Test that the read_integer_range function correctly reads a string representing an integer within a specified range.
        """
        readstr.return_value = '5'
        self.assertEqual(5, user_input.read_integer_range('', 0, 10))

    @mock.patch('src.user_input.read_string')
    def test_read_int_out_of_range_int_in_range(self, readstr):
        """
        Test that the read_integer_range function correctly reads a string representing an integer within a specified range after an out-of-range input.
        """
        readstr.side_effect = ['20', '5']
        self.assertEqual(5, user_input.read_integer_range('', 0, 10))

    @mock.patch('src.user_input.read_string')
    def test_read_float_in_range(self, readstr):
        """
        Test that the read_float_range function correctly reads a string representing a float within a specified range.
        """
        readstr.return_value = '5.5'
        self.assertEqual(5.5, user_input.read_float_range('', 0, 10))

    @mock.patch('src.user_input.read_string')
    def test_read_float_out_of_range_float_in_range(self, readstr):
        """
        Test that the read_float_range function correctly reads a string representing a float within a specified range after an out-of-range input.
        """
        readstr.side_effect = ['21.07', '5.5']
        self.assertEqual(5.5, user_input.read_float_range('', 0, 10))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_y(self, readstr):
        """
        Test that the read_bool function correctly reads a 'y' input.
        """
        readstr.return_value = 'y'
        self.assertEqual('y', user_input.read_bool(''))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_Y(self, readstr):
        """
        Test that the read_bool function correctly reads a 'Y' input.
        """
        readstr.return_value = 'Y'
        self.assertEqual('y', user_input.read_bool(''))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_n(self, readstr):
        """
        Test that the read_bool function correctly reads an 'n' input.
        """
        readstr.return_value = 'n'
        self.assertEqual('n', user_input.read_bool(''))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_N(self, readstr):
        """
        Test that the read_bool function correctly reads an 'N' input.
        """
        readstr.return_value = 'N'
        self.assertEqual('n', user_input.read_bool(''))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_invalid_valid(self, readstr):
        """
        Test that the read_bool function correctly reads a valid input after an invalid input.
        """
        readstr.side_effect = ['Aw', 'N']
        self.assertEqual('n', user_input.read_bool(''))