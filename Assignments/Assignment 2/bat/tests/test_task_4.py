import unittest
from unittest.mock import patch
from src.bat_ui import BatUI
from src.data_mgmt import DataManager

class TestBatUIMainMenu(unittest.TestCase):

    def setUp(self):
        self.data_manager = DataManager()
        self.ui = BatUI(self.data_manager)

    @patch('src.user_input.read_integer_range')
    def test_valid_input_loan_item(self, mock_read_integer_range):
        mock_read_integer_range.return_value = 1
        
        self.ui.run_current_screen()
        
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM")

    @patch('src.user_input.read_integer_range')
    def test_valid_input_return_item(self, mock_read_integer_range):
        mock_read_integer_range.return_value = 2
        
        self.ui.run_current_screen()

        self.assertEqual(self.ui.get_current_screen(), "RETURN ITEM")
    
    @patch('src.user_input.read_integer_range')
    def test_valid_input_search_patron(self, mock_read_integer_range):
        mock_read_integer_range.return_value = 3
        
        self.ui.run_current_screen()
        
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")

    @patch('src.user_input.read_integer_range')
    def test_valid_input_register_patron(self, mock_read_integer_range):
        mock_read_integer_range.return_value = 4
        
        self.ui.run_current_screen()
        
        self.assertEqual(self.ui.get_current_screen(), "REGISTER PATRON")

    @patch('src.user_input.read_integer_range')
    def test_valid_input_access_makerspace(self, mock_read_integer_range):
        mock_read_integer_range.return_value = 5
        
        self.ui.run_current_screen()
        
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE")

    @patch('src.user_input.read_integer_range')
    def test_valid_input_quit(self, mock_read_integer_range):
        mock_read_integer_range.return_value = 6
        
        self.ui.run_current_screen()
        
        self.assertEqual(self.ui.get_current_screen(), "QUIT")

    @patch('src.user_input.read_integer_range')
    def test_invalid_input_then_valid(self, mock_read_integer_range):
        mock_read_integer_range.side_effect = [10, -1, 1]
        
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")
        
        self.ui.run_current_screen()
        
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM")



if __name__ == '__main__':
    unittest.main()
