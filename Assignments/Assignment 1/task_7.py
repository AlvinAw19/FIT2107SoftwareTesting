'''
Unit tests for task 7 of assignment 1.

Reminder, the method you are testing is:
    can_borrow(item_type, patron_age, length_of_loan, outstanding_fees, gardening_training, carpentry_training)
Data types and descriptions are provided in the assignment specification.

You can assume that the can_borrow method is already imported into this python module,
so you can call "can_borrow" directly.

Author:
Student ID:
'''
import unittest

class TestCanBorrowItem(unittest.TestCase):
    def test_1(self):
        # Test number 1: Book, Age 18, Loan length 7, Outstanding fees 0.00, No training
        # Borrowing a book should always be allowed if no outstanding fee and regardless of age, loan length, or training.
        self.assertEqual(can_borrow("Book", 18, 7, 0.00, False, False), True)

    def test_2(self):
        # Test number 2: Book, Age 91, Loan length 14, Outstanding fees 0.00, Gardening training
        # Borrowing a book should always be allowed if no outstanding fee and regardless of age, loan length, or training.
        self.assertEqual(can_borrow("Book", 91, 14, 0.00, True, False), True)

    def test_3(self):
        # Test number 3: Book, Age 91, Loan length 7, Outstanding fees 21.07, Gardening and Carpentry training
        # Borrowing a book should be denied if there are outstanding fees except if the patron fall in age category 'elderly'.
        self.assertEqual(can_borrow("Book", 91, 7, 21.07, True, True), True)

    def test_4(self):
        # Test number 4: Book, Age 91, Loan length 2, Outstanding fees 0.00, Gardening and Carpentry training
        # Borrowing a book should always be allowed if no outstanding fee and regardless of age, loan length, or training.
        self.assertEqual(can_borrow("Book", 91, 2, 0.00, True, True), True)

    def test_5(self):
        # Test number 5: Book, Age 17, Loan length 7, Outstanding fees 0.00, Gardening and Carpentry training
        # Borrowing a book should always be allowed if no outstanding fee and regardless of age, loan length, or training.
        self.assertEqual(can_borrow("Book", 17, 7, 0.00, True, True), True)

    def test_6(self):
        # Test number 6: Carpentry, Age 18, Loan length 14, Outstanding fees 21.07, Gardening training
        # Borrowing a carpentry tool should be denied if there are outstanding fees.
        self.assertEqual(can_borrow("Carpentry", 18, 14, 21.07, True, False), False)

    def test_7(self):
        # Test number 7: Carpentry, Age 91, Loan length 7, Outstanding fees 21.07, Gardening training
        # Borrowing a carpentry tool should be denied if the patron is over 90 years old.
        self.assertEqual(can_borrow("Carpentry", 91, 7, 21.07, True, False), False)

    def test_8(self):
        # Test number 8: Carpentry, Age 17, Loan length 14, Outstanding fees 0.00, Carpentry training
        # Borrowing a carpentry tool should be denied if the patron is under 18 years old, even if they have training.
        self.assertEqual(can_borrow("Carpentry", 17, 14, 0.00, False, True), False)

    def test_9(self):
        # Test number 9: Carpentry, Age 17, Loan length 2, Outstanding fees 21.07, No training
        # Borrowing a carpentry tool should be denied if there are outstanding fees, regardless of age or training.
        self.assertEqual(can_borrow("Carpentry", 17, 2, 21.07, False, False), False)

    def test_10(self):
        # Test number 10: Gardening, Age 18, Loan length 2, Outstanding fees 21.07, Carpentry training
        # Borrowing a gardening tool should be denied if there are outstanding fees, even if the patron has training.
        self.assertEqual(can_borrow("Gardening", 18, 2, 21.07, False, True), False)

    def test_11(self):
        # Test number 11: Gardening, Age 91, Loan length 14, Outstanding fees 0.00, Carpentry training
        # Borrowing a gardening tool should be denied if the patron has not completed gardening training.
        self.assertEqual(can_borrow("Gardening", 91, 14, 0.00, False, True), False)

    def test_12(self):
        # Test number 12: Gardening, Age 17, Loan length 7, Outstanding fees 0.00, Gardening and Carpentry training
        # Borrowing a gardening tool should be allowed if there are no outstanding fees and the patron has completed gardening training.
        self.assertEqual(can_borrow("Gardening", 17, 7, 0.00, True, True), True)

    def test_13(self):
        # Test number 13: Gardening, Age 17, Loan length 2, Outstanding fees 21.07, Gardening training
        # Borrowing a gardening tool should be denied if there are outstanding fees, and patron not in age category 'elderly'.
        self.assertEqual(can_borrow("Gardening", 17, 2, 21.07, True, False), False)
