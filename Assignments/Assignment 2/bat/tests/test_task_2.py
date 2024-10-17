import unittest
from src.business_logic import can_borrow_carpentry_tool

class TestCanBorrowCarpentryTool(unittest.TestCase):
    def test_all_conditions_false(self):
        self.assertTrue(can_borrow_carpentry_tool(66, 14, 0, True))  # Test case 1
    
    def test_fees_owed_greater_0(self):
        self.assertFalse(can_borrow_carpentry_tool(66, 14, 100, True))  # Test case 5
    
    def test_patron_age_lesser_equal_18(self):
        self.assertFalse(can_borrow_carpentry_tool(6, 14, 0, True))  # Test case 3
    
    def test_patron_age_greater_equal_90(self):
        self.assertFalse(can_borrow_carpentry_tool(96, 14, 0, True))  # Test case 2

if __name__ == '__main__':
    unittest.main()