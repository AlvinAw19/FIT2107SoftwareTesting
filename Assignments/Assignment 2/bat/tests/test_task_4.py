import unittest
from unittest import mock
from src.bat_ui import BatUI
from src.data_mgmt import DataManager

class TestBatUIMainMenu(unittest.TestCase):
    """
    Unit tests for the main menu options of the BAT system.
    Tests whether the correct screen is displayed based on the user's input.
    """

    def setUp(self):
        """
        Sets up the necessary objects before each test.
        Initializes DataManager and BatUI instances to be used during testing.
        """
        self.data_manager = DataManager()
        self.ui = BatUI(self.data_manager)

    @mock.patch("src.user_input.read_string")
    def test_valid_input_loan_item(self, mock_read_string):
        """
        Tests that the system navigates to the 'Loan Item' screen when the user inputs 1.
        
        mock_read_string: Mock input for reading string inputs.
        """
        mock_read_string.return_value = 1  # Mock user input as '1' for loan item.

        self.ui.run_current_screen()  # Run the main menu screen.
        
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM")  # Assert correct screen is displayed.

    @mock.patch("src.user_input.read_string")
    def test_valid_input_return_item(self, mock_read_string):
        """
        Tests that the system navigates to the 'Return Item' screen when the user inputs 2.
        
        mock_read_string: Mock input for reading string inputs.
        """
        mock_read_string.return_value = 2  # Mock user input as '2' for return item.
        
        self.ui.run_current_screen()  # Run the main menu screen.

        self.assertEqual(self.ui.get_current_screen(), "RETURN ITEM")  # Assert correct screen is displayed.
    
    @mock.patch("src.user_input.read_string")
    def test_valid_input_search_patron(self, mock_read_string):
        """
        Tests that the system navigates to the 'Search for Patron' screen when the user inputs 3.
        
        mock_read_string: Mock input for reading string inputs.
        """
        mock_read_string.return_value = 3  # Mock user input as '3' for search patron.
        
        self.ui.run_current_screen()  # Run the main menu screen.
        
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")  # Assert correct screen is displayed.

    @mock.patch("src.user_input.read_string")
    def test_valid_input_register_patron(self, mock_read_string):
        """
        Tests that the system navigates to the 'Register Patron' screen when the user inputs 4.
        
        mock_read_string: Mock input for reading string inputs.
        """
        mock_read_string.return_value = 4  # Mock user input as '4' for register patron.
        
        self.ui.run_current_screen()  # Run the main menu screen.
        
        self.assertEqual(self.ui.get_current_screen(), "REGISTER PATRON")  # Assert correct screen is displayed.

    @mock.patch("src.user_input.read_string")
    def test_valid_input_access_makerspace(self, mock_read_string):
        """
        Tests that the system navigates to the 'Access Makerspace' screen when the user inputs 5.
        
        mock_read_string: Mock input for reading string inputs.
        """
        mock_read_string.return_value = 5  # Mock user input as '5' for access makerspace.
        
        self.ui.run_current_screen()  # Run the main menu screen.
        
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE")  # Assert correct screen is displayed.

    @mock.patch("src.user_input.read_string")
    def test_valid_input_quit(self, mock_read_string):
        """
        Tests that the system exits (navigates to 'Quit' screen) when the user inputs 6.
        
        mock_read_string: Mock input for reading string inputs.
        """
        mock_read_string.return_value = 6  # Mock user input as '6' for quit.
        
        self.ui.run_current_screen()  # Run the main menu screen.
        
        self.assertEqual(self.ui.get_current_screen(), "QUIT")  # Assert correct screen is displayed.

    @mock.patch("src.user_input.read_string")
    def test_invalid_input_then_valid(self, mock_read_string):
        """
        Tests that the system handles invalid inputs and proceeds when a valid input is provided.
        It simulates user first entering invalid inputs, followed by a valid input of 1 (Loan Item).
        
        mock_read_string: Mock input for reading string inputs, including invalid inputs.
        """
        # Simulate invalid inputs first (10, -1, string input), followed by valid input '1' for loan item.
        mock_read_string.side_effect = [10, -1, "Aw Shen Yang", 33520089, True, 1]  
        
        self.ui.run_current_screen()  # Run the main menu screen.
        
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM")  # Assert correct screen after valid input.

if __name__ == "__main__":
    unittest.main()
