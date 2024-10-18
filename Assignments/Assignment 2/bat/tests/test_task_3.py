import unittest
from src.business_logic import can_use_makerspace

class TestCanUseMakerspace(unittest.TestCase):
    """
    Unit tests for the `can_use_makerspace` method from `business_logic.py`.
    
    These tests cover all the different scenarios required to achieve 100% path coverage, ensuring
    that the logic for determining whether a patron can use the makerspace behaves as expected.
    
    Test cases include patrons with different age classifications (minor, elderly, adult),
    varying fee amounts, and whether they have completed makerspace training.
    """

    def test_no_training(self):
        """ 
        Test case where the patron has not completed the makerspace training. 
        
        Expected result: False, since training is required to use the makerspace.
        """
        self.assertFalse(can_use_makerspace(66, 0, False))

    def test_patron_type_error(self):
        """ 
        Test case where the patron type is "ERROR" (invalid age). 
        
        Expected result: False, since an invalid age should prevent the patron from using the makerspace.
        """
        self.assertFalse(can_use_makerspace(-10, 0, True))

    def test_patron_type_minor_or_elderly(self):
        """ 
        Test case where the patron is either a Minor or Elderly. 
        
        Expected result: False, since minors and elderly patrons are not allowed to use the makerspace.
        """
        # Minor test
        self.assertFalse(can_use_makerspace(10, 0, True))  # Minor patron
        # Elderly test
        self.assertFalse(can_use_makerspace(96, 0, True))  # Elderly patron

    def test_adult_with_outstanding_fees(self):
        """ 
        Test case where the patron is an adult with outstanding fees. 
        
        Expected result: False, as outstanding fees after discount prevent the use of the makerspace.
        """
        # Assume an adult with some fees remaining after discount
        self.assertFalse(can_use_makerspace(66, 100, True))  # Fees owed after discount

    def test_adult_with_no_outstanding_fees(self):
        """ 
        Test case where the patron is an adult with no outstanding fees. 
        
        Expected result: True, as an adult with no fees and completed training should be allowed to use the makerspace.
        """
        # Assume an adult with no fees remaining after discount
        self.assertTrue(can_use_makerspace(66, 0, True))  # No fees owed

if __name__ == '__main__':
    unittest.main()
