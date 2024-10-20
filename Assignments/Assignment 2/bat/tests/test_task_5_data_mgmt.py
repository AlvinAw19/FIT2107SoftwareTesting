import unittest
from src.data_mgmt import DataManager
from src.borrowable_item import BorrowableItem
import src.config as config
import json

class TestDataMgmtClass(unittest.TestCase):
    """
    Unit tests for the DataManager class.
    """

    def setUp(self):
        """
        Set up the test environment.

        This method is called before each test. It initializes an instance of the DataManager class
        and sets up some test data.
        """
        self.data_manager = DataManager()
        self.patron_name = "Alvin Aw"
        self.patron_age = 20
        self.item_name = "Tesla Model X"
        self.item_id = 101
        self.item_type = "Car"
        self.year = 2024
        self.number_owned = 2
        self.on_loan = 0

    def test_patron_register(self):
        """
        Test the register_patron method.

        This test verifies that a new patron is correctly registered and added to the patron data.
        """
        self.data_manager.register_patron(self.patron_name, self.patron_age)
        
        self.assertEqual(len(self.data_manager._patron_data), 101)
        new_patron = self.data_manager._patron_data[-1]
        self.assertEqual(new_patron._id, 101)
        self.assertEqual(new_patron._name, self.patron_name)
        self.assertEqual(new_patron._age, self.patron_age)

    def test_patrons_data(self):
        """
        Test the load_patrons method.

        This test verifies that the patron data is correctly loaded.
        """
        self.assertEqual(len(self.data_manager._patron_data), 100)

    def test_catalogue_data(self):
        """
        Test the load_catalogue method.

        This test verifies that the catalogue data is correctly loaded.
        """
        self.assertEqual(len(self.data_manager._catalogue_data), 7)

    def test_patrons_save(self):
        """
        Test the save_patrons method.

        This test verifies that the patron data is correctly saved to a file.
        """
        config.PATRON_DATA = "test_save_patron_data.json"

        self.data_manager.register_patron(self.patron_name, self.patron_age)
        self.data_manager.save_patrons()

        with open("test_save_patron_data.json", 'r') as saved_patron_file:
            saved_patrons_data = json.load(saved_patron_file)

        self.assertEqual(len(saved_patrons_data), 101)
        self.assertEqual(saved_patrons_data[100]["name"], self.patron_name)
        self.assertEqual(saved_patrons_data[100]["age"], self.patron_age)

        config.PATRON_DATA = "data/patrons.json"

    def test_catalogue_save(self):
        """
        Test the save_catalogue method.

        This test verifies that the catalogue data is correctly saved to a file.
        """
        config.CATALOGUE_DATA = "test_save_catalogue_data.json"

        borrowable = BorrowableItem()
        borrowable.load_data({
            "item_id": self.item_id,
            "item_name": self.item_name,
            "item_type": self.item_type,
            "year": self.year,
            "number_owned": self.number_owned,
            "on_loan": self.on_loan,
        })

        self.data_manager._catalogue_data = [borrowable_item]

        self.data_manager.save_catalogue()

        with open("test_save_catalogue_data.json", 'r') as saved_catalogue_file:
            saved_catalogue_data = json.load(saved_catalogue_file)
        
        self.assertEqual(len(saved_catalogue_data), 1)
        self.assertEqual(saved_catalogue_data[0]["item_id"], self.item_id)
        self.assertEqual(saved_catalogue_data[0]["item_name"], self.item_name)
        self.assertEqual(saved_catalogue_data[0]["item_type"], self.item_type)
        self.assertEqual(saved_catalogue_data[0]["year"], self.year)
        self.assertEqual(saved_catalogue_data[0]["number_owned"], self.number_owned)
        self.assertEqual(saved_catalogue_data[0]["on_loan"], self.on_loan)

        config.CATALOGUE_DATA = "data/catalogue.json"

    def test_error_patron_load(self):
        """
        Test the load_patrons method with an invalid file path.

        This test verifies that the load_patrons method correctly handles errors when the file path is invalid.
        """
        config.PATRON_DATA = "invalid_path.json"

        error_flag = False

        try:
            self.data_manager.load_patrons()
        except SystemExit:
            error_flag = True

        self.assertTrue(error_flag)

        config.PATRON_DATA = "data/patrons.json"

    def test_error_catalogue_load(self):
        """
        Test the load_catalogue method with an invalid file path.

        This test verifies that the load_catalogue method correctly handles errors when the file path is invalid.
        """
        config.CATALOGUE_DATA = "invalid_catalogue_path.json"

        error_flag = False

        try:
            self.data_manager.load_catalogue()
        except SystemExit:
            error_flag = True

        self.assertTrue(error_flag)

        config.CATALOGUE_DATA = "data/catalogue.json"

if __name__ == '__main__':
    unittest.main()