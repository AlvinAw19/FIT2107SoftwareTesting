'''
Feasible paths:
1: 135->148->150->151->153->154->161->164
2: 135->148->150->151->153->155->156->161->164
3: 135->148->150->151->153->155->157->158->159->161->164
4: 135->148->150->151->153->155->157->158->159->161->162->164

Author: Aw Shen Yang
Student ID: 33520089
'''

import unittest
from src.business_logic import can_use_makerspace

class TestCanUseMakerspace(unittest.TestCase):
    def test_patron_type_error(self):
        """ 
        Test path 1: 135->148->150->151->153->154->161->164
        
        Test case where the patron type is "ERROR" (invalid age). 
        
        Expected result: False, since an invalid age should prevent the patron from using the makerspace.
        """
        self.assertFalse(can_use_makerspace(-10, 0, True))

    def test_patron_type_minor_or_elderly(self):
        """ 
        Test path 2: 135->148->150->151->153->155->156->161->164
        
        Test case where the patron is either a Minor or Elderly. 
        
        Expected result: False, since minors and elderly patrons are not allowed to use the makerspace.
        """
        # Minor test
        self.assertFalse(can_use_makerspace(10, 0, True)) 

    def test_adult_with_no_outstanding_fees(self):
        """ 
        Test path 3: 135->148->150->151->153->155->157->158->159->161->164
        
        Test case where the patron is an adult with no outstanding fees. 
        
        Expected result: True, as an adult with no fees and completed training should be allowed to use the makerspace.
        """
        # Assume an adult with no fees remaining after discount
        self.assertTrue(can_use_makerspace(66, 0, True)) 

    def test_adult_with_outstanding_fees(self):
        """ 
        Test path 4: 135->148->150->151->153->155->157->158->159->161->162->164
        
        Test case where the patron is an adult with outstanding fees. 
        
        Expected result: False, as outstanding fees after discount prevent the use of the makerspace.
        """
        # Assume an adult with some fees remaining after discount
        self.assertFalse(can_use_makerspace(66, 100, True))  

    
if __name__ == '__main__':
    unittest.main()
