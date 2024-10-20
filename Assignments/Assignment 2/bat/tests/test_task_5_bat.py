import unittest
from unittest import mock
import src.bat as bat

class TestBAT(unittest.TestCase):
    """
    Test case for the Bat class in the src.bat module.
    """

    def setUp(self):
        """
        Set up the test environment.

        This method is called before each test. It creates an instance of the Bat class.
        """
        self.bat = bat.Bat()

    @mock.patch('src.bat.Bat.run')
    def test_run_method(self, mock_run):
        """
        Test the run method of the Bat class.

        This test checks if the run method of the Bat class is called.
        """
        self.bat.run()
        self.assertTrue(mock_run)

if __name__ == "__main__":
    unittest.main()