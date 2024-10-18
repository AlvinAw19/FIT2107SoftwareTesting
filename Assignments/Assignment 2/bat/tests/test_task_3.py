import unittest
from src.business_logic import can_use_makerspace

class TestCanUseMakerspace(unittest.TestCase):

    """
    def test_no_training(self):
        # Test case where the patron has not completed the makerspace training.
        self.assertFalse(can_use_makerspace(66, 0, False))
    """

    def test_patron_type_error(self):
        """ Test case where the patron type is "ERROR". """
        self.assertFalse(can_use_makerspace(-10, 0, True))

    def test_patron_type_minor_or_elderly(self):
        """ Test case where the patron is either a Minor or Elderly. """
        # Minor test
        self.assertFalse(can_use_makerspace(10, 0, True))  # Minor patron
        # Elderly test
        self.assertFalse(can_use_makerspace(96, 0, True))  # Elderly patron

    def test_adult_with_outstanding_fees(self):
        """ Test case where the patron is an adult with outstanding fees. """
        # Assume an adult with some fees remaining after discount
        self.assertFalse(can_use_makerspace(66, 100, True))  # Fees owed after discount

    def test_adult_with_no_outstanding_fees(self):
        """ Test case where the patron is an adult with no outstanding fees. """
        # Assume an adult with no fees remaining after discount
        self.assertTrue(can_use_makerspace(66, 0, True))  # No fees owed

if __name__ == '__main__':
    unittest.main()