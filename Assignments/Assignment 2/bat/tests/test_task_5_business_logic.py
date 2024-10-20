import unittest
from unittest import mock
from datetime import date
from src.business_logic import *
from src.patron import *
from src.borrowable_item import *
from src.data_mgmt import DataManager

class TestPatronType(unittest.TestCase):
    """
    Unit tests for the type_of_patron function.
    """

    def test_error(self):
        """
        Verify that a negative age returns 'ERROR'.
        """
        self.assertEqual(type_of_patron(-1), "ERROR", "Expected 'ERROR' for negative age.")

    def test_minor(self):
        """
        Verify that an age of 17 returns 'Minor'.
        """
        self.assertEqual(type_of_patron(17), "Minor", "Expected 'Minor' for age 17.")

    def test_adult(self):
        """
        Verify that an age of 18 returns 'Adult'.
        """
        self.assertEqual(type_of_patron(18), "Adult", "Expected 'Adult' for age 18.")

    def test_elderly(self):
        """
        Verify that an age of 91 returns 'Elderly'.
        """
        self.assertEqual(type_of_patron(91), "Elderly", "Expected 'Elderly' for age 91.")

class TestBorrowable(unittest.TestCase):
    """
    Unit tests for the can_borrow function.
    """

    def test_book(self):
        """
        Verify that a minor with no fees can borrow a book.
        """
        self.assertTrue(can_borrow("Book", 17, 14, 0, False, False))
    
    def test_book_long_loan(self):
        """
        Verify that an adult with no fees cannot borrow a book for 58 days.
        """
        self.assertFalse(can_borrow("Book", 30, 58, 0, False, False))
    
    def test_book_fees_owned(self):
        """
        Verify that a minor with fees cannot borrow a book.
        """
        self.assertFalse(can_borrow("Book", 17, 14, 50, False, False))

    def test_gardening_tool(self):
        """
        Verify that an adult with a long loan cannot borrow a gardening tool.
        """
        self.assertFalse(can_borrow("Gardening tool", 30, 30, 0, True, False))
    
    def test_gardening_tool_fees_owned(self):
        """
        Verify that an adult with fees cannot borrow a gardening tool.
        """
        self.assertFalse(can_borrow("Gardening tool", 30, 14, 50, True, False))
    
    def test_gardening_tool_long_loan(self):
        """
        Verify that an adult with no fees cannot borrow a gardening tool for 29 days.
        """
        self.assertFalse(can_borrow("Gardening tool", 30, 14, 29, True, False))
    
    def test_gardening_tool_training(self):
        """
        Verify that an adult with training can borrow a gardening tool.
        """
        self.assertTrue(can_borrow("Gardening tool", 30, 14, 0, True, False))

    def test_carpentry_tool(self):
        """
        Verify that an elderly patron cannot borrow a carpentry tool.
        """
        self.assertFalse(can_borrow("Carpentry tool", 90, 14, 0, False, True))
    
    def test_carpentry_tool_long_loan(self):
        """
        Verify that an adult cannot borrow a carpentry tool for more than 14 days.
        """
        self.assertFalse(can_borrow("Carpentry tool", 30, 16, 0, False, True))

    def test_invalid_item(self):
        """
        Verify that an invalid item type returns False.
        """
        self.assertFalse(can_borrow("Invalid", 20, 14, 0, False, False))

class TestCalculateDiscount(unittest.TestCase):
    """
    Unit tests for the calculate_discount function.
    """

    def test_lesser_50(self):
        """
        Verify that patrons under 50 receive no discount.
        """
        self.assertEqual(calculate_discount(49), 0)

    def test_50_to_64(self):
        """
        Verify that patrons aged 50 to 64 receive a 10% discount.
        """
        self.assertEqual(calculate_discount(55), 10)

    def test_65_to_89(self):
        """
        Verify that patrons aged 65 to 89 receive a 15% discount.
        """
        self.assertEqual(calculate_discount(70), 15)

    def test_greater_equal_90(self):
        """
        Verify that patrons aged 90 and over receive a 100% discount.
        """
        self.assertEqual(calculate_discount(100), 100)

    def test_error(self):
        """
        Verify that an invalid age returns 'ERROR'.
        """
        self.assertEqual(calculate_discount(-10), "ERROR")

class TestLoanLength(unittest.TestCase):
    """
    Unit tests for the Loan class and process_loan function.
    """

    def setUp(self):
        """
        Prepare the test environment.

        This method is called before each test. It creates instances of Patron, DataManager, and Loan.
        """
        self.patron = Patron()
        self.data_manager = DataManager()
        self.item = self.data_manager._catalogue_data[0]
        self.loan = Loan(self.item, date(2024, 10, 19))

    @mock.patch('src.business_logic.can_borrow')
    def test_valid_loan(self, mock_can_borrow):
        """
        Verify the process_loan method with a successful loan.

        This test checks if the process_loan function correctly processes a loan when can_borrow returns True.
        """
        mock_can_borrow.return_value = True
        process_loan(self.patron, self.item, 10)
        self.assertEqual(self.item._on_loan, 2)
        self.assertEqual(len(self.patron._loans), 1)

    @mock.patch('src.business_logic.can_borrow')
    def test_invalid_loan(self, mock_can_borrow):
        """
        Verify the process_loan method with an unsuccessful loan.

        This test checks if the process_loan function correctly handles a loan when can_borrow returns False.
        """
        mock_can_borrow.return_value = False
        process_loan(self.patron, self.item, 10)
        self.assertEqual(self.item._on_loan, 1)
        self.assertEqual(len(self.patron._loans), 0)

    @mock.patch('src.business_logic.can_borrow')
    def test_loan_with_fees(self, mock_can_borrow):
        """
        Verify the process_loan method when the patron has outstanding fees.

        This test checks if the process_loan function correctly handles a loan when the patron has fees.
        """
        self.patron._fees = 10
        mock_can_borrow.return_value = False
        process_loan(self.patron, self.item, 10)
        self.assertEqual(self.item._on_loan, 1)
        self.assertEqual(len(self.patron._loans), 0)

if __name__ == '__main__':
    unittest.main()