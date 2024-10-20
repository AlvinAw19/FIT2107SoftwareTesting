import unittest
import src.search as search
import src.data_mgmt as data_mgmt

class TestSearch(unittest.TestCase):
    """
    Test the search functions in the search module.
    """

    def setUp(self):
        """
        Set up the test environment.

        This method is called before each test. It creates an instance of the DataManager class
        and loads the patron data.
        """
        self.manager = data_mgmt.DataManager()
        self.manager.load_patrons()

    def test_valid_name_search(self):
        """
        Test the find_patron_by_name function with a valid name.

        This test checks if the function correctly finds a patron by the name "John Doe".
        """
        valid_name = search.find_patron_by_name("John Doe", self.manager._patron_data)

        self.assertEqual(len(valid_name), 1)
        self.assertEqual(valid_name[0]._name, "John Doe")

    def test_invalid_name_search(self):
        """
        Test the find_patron_by_name function with an invalid name.

        This test checks if the function correctly returns an empty list when the name "John John" is not found.
        """
        invalid_name = search.find_patron_by_name("John John", self.manager._patron_data)

        self.assertEqual(len(invalid_name), 0)

    def test_valid_age_search(self):
        """
        Test the find_patron_by_age function with a valid age.

        This test checks if the function correctly finds a patron by the age 10.
        """
        valid_age = search.find_patron_by_age(10, self.manager._patron_data)

        self.assertEqual(len(valid_age), 1)
        self.assertEqual(valid_age[0]._age, 10)
        self.assertEqual(valid_age[0]._name, "Paula Brooks")

    def test_invalid_age_search(self):
        """
        Test the find_patron_by_age function with an invalid age.

        This test checks if the function correctly returns an empty list when the age 200 is not found.
        """
        invalid_age = search.find_patron_by_age(200, self.manager._patron_data)

        self.assertEqual(len(invalid_age), 0)

    def test_valid_name_and_age_search(self):
        """
        Test the find_patron_by_name_and_age function with a valid name and age.

        This test checks if the function correctly finds a patron by the name "Paula Brooks" and age 10.
        """
        valid_name_age = search.find_patron_by_name_and_age("Paula Brooks", 10, self.manager._patron_data)

        self.assertEqual(valid_name_age._name, "Paula Brooks")
        self.assertEqual(valid_name_age._age, 10)

    def test_invalid_name_and_age_search(self):
        """
        Test the find_patron_by_name_and_age function with an invalid name and age.

        This test checks if the function correctly returns None when the name "John John" and age 200 are not found.
        """
        invalid_name_age = search.find_patron_by_name_and_age("John John", 200, self.manager._patron_data)

        self.assertEqual(invalid_name_age, None)