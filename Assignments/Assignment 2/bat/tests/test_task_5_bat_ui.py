import unittest
from unittest import mock
from src.bat_ui import BatUI
import src.data_mgmt as data_mgmt
import src.borrowable_item as borrowable_item


class TestBatUI(unittest.TestCase):
    """
    Unit tests for the loan item functionality in the UI
    """
    def setUp(self):
        self.data_mgmt = data_mgmt.DataManager()
        self.ui = BatUI(self.data_mgmt)
        self.mock_patron = self.data_mgmt._patron_data[0]

    @mock.patch("src.business_logic.process_loan")
    @mock.patch("src.user_input.read_integer_range")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_bool")
    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_valid_loan(self, read_integer, find_item_by_id, read_bool, read_string, read_age,
                                find_patron_by_name_and_age, integer_range, loan_process):
        """
        Verifies the successful loan of an item
        """
        read_integer.return_value = 7
        find_item_by_id.return_value = borrowable_item.BorrowableItem()
        read_bool.return_value = "y"
        read_string.return_value = "John Doe"
        read_age.return_value = 95
        find_patron_by_name_and_age.return_value = self.mock_patron
        integer_range.return_value = 7
        loan_process.return_value = True

        self.ui._current_screen = self.ui._loan_item()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.business_logic.process_loan")
    @mock.patch("src.user_input.read_integer_range")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_bool")
    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_unvalid_loan(self, read_integer, find_item_by_id, read_bool, read_string, read_age,
                                  find_patron_by_name_and_age, integer_range, loan_process):
        """
        Verifies the unsuccessful loan of an item
        """
        read_integer.return_value = 7
        find_item_by_id.return_value = borrowable_item.BorrowableItem()
        read_bool.return_value = "y"
        read_string.return_value = "John Doe"
        read_age.return_value = 95
        find_patron_by_name_and_age.return_value = self.mock_patron
        integer_range.return_value = 7
        loan_process.return_value = False

        self.ui._current_screen = self.ui._loan_item()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.user_input.read_bool")
    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_cancel_loan(self, read_integer, find_item_by_id, read_bool):
        """
        Verifies the cancellation of the loan process
        """
        read_integer.return_value = 7
        find_item_by_id.return_value = borrowable_item.BorrowableItem()
        read_bool.return_value = "n"

        self.ui._current_screen = self.ui._loan_item()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_loan_invalid_item(self, mock_inp, mock_search):
        """
        Verifies the loan attempt of a non-existent item
        """
        mock_inp.return_value = -1
        mock_search.return_value = None

        self.ui._current_screen = self.ui._loan_item()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_bool")
    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_loan_item_invalid_patron(self, read_integer, find_item_by_id, read_bool, read_string, read_age,
                                              find_patron_by_name_and_age):
        """
        Verifies the loan of an item to a non-existent patron
        """
        read_integer.return_value = 7
        find_item_by_id.return_value = borrowable_item.BorrowableItem()
        read_bool.return_value = "y"
        read_string.return_value = "John Doe"
        read_age.return_value = 95
        find_patron_by_name_and_age.return_value = None

        self.ui._current_screen = self.ui._loan_item()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.business_logic.process_return")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_valid_return_item(self, read_string, read_integer, find_patron_name_and_age, read_integer2, return_process):
        """
        Verifies the successful return of an item
        """
        read_string.return_value = "John Doe"
        read_integer.return_value = 95
        find_patron_name_and_age.return_value = self.mock_patron
        read_integer2.return_value = 1
        return_process.return_value = True

        self.ui._current_screen = self.ui._return_item()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.business_logic.process_return")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_return_many_item(self, read_string, read_integer, find_patron_by_name_and_age, read_integer2, return_process):
        """
        Verifies the successful return of an item after multiple incorrect attempts
        """
        read_string.return_value = "John Doe"
        read_integer.return_value = 95
        find_patron_by_name_and_age.return_value = self.mock_patron
        read_integer2.side_effect = [7, 2, 1]
        return_process.return_value = True

        self.ui._current_screen = self.ui._return_item()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_return_invalid_patron(self, read_string, read_int, find_patron_by_name_and_age):
        """
        Verifies the return of an item to a non-existent patron
        """
        read_string.return_value = "John Doe"
        read_int.return_value = 95
        find_patron_by_name_and_age.return_value = None

        self.ui_current_screen = self.ui._return_item()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.search.find_patron_by_name")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_integer_range")
    def test_valid_search_patron(self, read_integer_range, read_string, find_patron_by_name):
        """
        Verifies the successful search for a patron by name
        """
        read_integer_range.return_value = 1
        read_string.return_value = "John Doe"
        find_patron_by_name.return_value = [self.mock_patron]

        self.ui._current_screen = self.ui._search_for_patron()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")

    @mock.patch("src.search.find_patron_by_name")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_integer_range")
    def test_invalid_search_patron(self, read_integer_range, read_string, find_patron_by_name):
        """
        Verifies the unsuccessful search for a patron by name
        """
        read_integer_range.return_value = 1
        read_string.return_value = "John Doe"
        find_patron_by_name.return_value = []

        self.ui._current_screen = self.ui._search_for_patron()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")

    @mock.patch("src.search.find_patron_by_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_integer_range")
    def test_valid_search_age(self, read_integer_range, read_integer, find_patron_by_age):
        """
        Verifies the successful search for a patron by age
        """
        read_integer_range.return_value = 2
        read_integer.return_value = 95
        find_patron_by_age.return_value = [self.mock_patron]

        self.ui._current_screen = self.ui._search_for_patron()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")

    @mock.patch("src.search.find_patron_by_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_integer_range")
    def test_invalid_search_age(self, read_integer_range, read_integer, find_patron_by_age):
        """
        Verifies the unsuccessful search for a patron by age
        """
        read_integer_range.return_value = 2
        read_integer.return_value = 95
        find_patron_by_age.return_value = []

        self.ui._current_screen = self.ui._search_for_patron()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")

    @mock.patch("src.user_input.read_integer")
    def test_reject_search(self, read_integer):
        """
        Verifies the cancellation of the search for a patron
        """
        read_integer.return_value = 3

        self.ui._current_screen = self.ui._search_for_patron()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.search.find_patron_by_name")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_integer")
    def test_invalid_input(self, read_int, read_string, find_patron_by_name):
        """
        Verifies the search for a patron with invalid input
        """
        read_int.side_effect = [0, 4, 1]
        read_string.return_value = "John Doe"
        find_patron_by_name.return_value = [self.mock_patron]

        self.ui._current_screen = self.ui._search_for_patron()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")

    @mock.patch("src.user_input.read_integer_range")
    @mock.patch("src.user_input.read_string")
    def test_valid_register(self, read_string, read_integer_range):
        """
        Verifies the successful registration of a patron
        """
        read_string.return_value = "John Doe"
        read_integer_range.return_value = 95

        self.ui._current_screen = self.ui._register_patron()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.business_logic.can_use_makerspace")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_valid_makerspace_access(self, read_string, read_integer, find_patron_name_and_age, can_use_makerspace):
        """
        Verifies the successful access to the makerspace
        """
        read_string.return_value = "Jane Smith"
        read_integer.return_value = 23
        find_patron_name_and_age.return_value = self.mock_patron
        can_use_makerspace.return_value = True

        self.ui._current_screen = self.ui._access_makerspace()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.business_logic.can_use_makerspace")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_invalid_makerspace_access(self, read_string, read_integer, find_patron_name_and_age, can_use_makerspace):
        """
        Verifies the unsuccessful access to the makerspace
        """
        read_string.return_value = "John Doe"
        read_integer.return_value = 95
        find_patron_name_and_age.return_value = self.mock_patron
        can_use_makerspace.return_value = False

        self.ui._current_screen = self.ui._access_makerspace()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_invalid_makerspace_name(self, read_string, read_integer, find_patron_by_name_and_age):
        """
        Verifies the access to the makerspace with an invalid name
        """
        read_string.return_value = "Aw Shen Yang"
        read_integer.return_value = 2107
        find_patron_by_name_and_age.return_value = None

        self.ui._current_screen = self.ui._access_makerspace()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")


if __name__ == '__main__':
    unittest.main()
