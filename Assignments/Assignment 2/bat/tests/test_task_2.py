"""
Let A = (fees_owed > 0)
Let B = (patron_age <= 18)
Let C = (patron_age >= 90)

Possible tests:
1: A = F, B = F, C = F, Outcome: T (Patron can borrow the tool)
2: A = F, B = F, C = T, Outcome: F (fees_owed == 0, patron_age >= 90)
3: A = F, B = T, C = F, Outcome: F (fees_owed == 0, patron_age <= 18)
4: A = T, B = F, C = F, Outcome: F (fees_owed > 0, patron_age > 18 and < 90)
5: A = T, B = T, C = F, Outcome: F (fees_owed > 0, patron_age <= 18)

Possible optimal test set using MC/DC:
-1, 2, 3, 4

We have chosen this optimal test set, {1, 2, 3, 4}.

Author: Aw Shen Yang
Student ID: 33520089
"""

import unittest
from src.business_logic import can_borrow_carpentry_tool


class TestCanBorrowCarpentryTool(unittest.TestCase):
    # Test 1: A = F, B = F, C = F, Outcome: T 
    # All conditions are false, i.e, Patron can borrow the tool)
    def test_f_f_f(self):
        self.assertTrue(can_borrow_carpentry_tool(66, 14, 0, True)) 
    
    # Test 2: A = F, B = F, C = T, Outcome: F 
    # (fees_owed == 0, patron_age >= 90), i.e, Patron age is greater than or equal to 90
    def test_f_f_t(self):
        self.assertFalse(can_borrow_carpentry_tool(96, 14, 0, True))  
    
    # Test 3: A = F, B = T, C = F, Outcome: F 
    # (fees_owed == 0, patron_age <= 18), i.e, Patron age is lesser than or equal to 18
    def test_f_t_f(self):
        self.assertFalse(can_borrow_carpentry_tool(6, 14, 0, True))  
    
    # Test 4: A = T, B = F, C = F, Outcome: F 
    # (fees_owed > 0, patron_age > 18 and < 90), i.e, Patron owes fees and age is between 18 and 90
    def test_t_f_f(self):
        self.assertFalse(can_borrow_carpentry_tool(66, 14, 100, True)) 

if __name__ == '__main__':
    unittest.main()
