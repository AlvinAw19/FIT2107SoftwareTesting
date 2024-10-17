import unittest
from src.business_logic import can_borrow_carpentry_tool

"""
Possible tests (all combinations):
1: A=False, B=False, C=False, Outcome=True
2: A=False, B=False, C=True, Outcome=False
3: A=False, B=True, C=False, Outcome=False
4: A=False, B=True, C=True, Outcome=False
5: A=True, B=False, C=False, Outcome=False
6: A=True, B=False, C=True, Outcome=False
7: A=True, B=True, C=False, Outcome=False
8: A=True, B=True, C=True, Outcome=False

Optimal test set using MC/DC:
- Test 1: A=False, B=False, C=False (fees_owed == 0, patron_age > 18 and < 90), Outcome=True
- Test 5: A=True, B=False, C=False (fees_owed > 0, patron_age > 18 and < 90), Outcome=False
- Test 3: A=False, B=True, C=False (fees_owed == 0, patron_age <= 18), Outcome=False
- Test 2: A=False, B=False, C=True (fees_owed == 0, patron_age >= 90), Outcome=False

We have chosen this optimal test set.
"""

class TestCanBorrowCarpentryTool(unittest.TestCase):
    # Test 1: A=False, B=False, C=False (fees_owed == 0, patron_age > 18 and < 90)
    # Outcome=True
    def test_all_conditions_false(self):
        self.assertTrue(can_borrow_carpentry_tool(66, 14, 0, True))  # Test case 1
    
    # Test 5: A=True, B=False, C=False (fees_owed > 0, patron_age > 18 and < 90)
    # Outcome=False
    def test_fees_owed_greater_0(self):
        self.assertFalse(can_borrow_carpentry_tool(66, 14, 100, True))  # Test case 5
    
    # Test 3: A=False, B=True, C=False (fees_owed == 0, patron_age <= 18)
    # Outcome=False
    def test_patron_age_lesser_equal_18(self):
        self.assertFalse(can_borrow_carpentry_tool(6, 14, 0, True))  # Test case 3
    
    # Test 2: A=False, B=False, C=True (fees_owed == 0, patron_age >= 90)
    # Outcome=False
    def test_patron_age_greater_equal_90(self):
        self.assertFalse(can_borrow_carpentry_tool(96, 14, 0, True))  # Test case 2

if __name__ == '__main__':
    unittest.main()
