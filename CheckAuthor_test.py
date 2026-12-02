import unittest
from validator import checkAuthor, WrongAuthorError


class TestCheckAuthor(unittest.TestCase):

    # Test 1: Valid author
    def test_valid_author(self):
        self.assertEqual(checkAuthor("J.K. Rowling"), "J.K. Rowling")

    # Test 2: Remove unnecessary spaces
    def test_author_with_spaces(self):
        self.assertEqual(checkAuthor("  Stephen King  "), "Stephen King")

    # Test 3: Empty author
    def test_empty_author(self):
        self.assertEqual(checkAuthor(""), "Unknown Author")

    # Test 4: Author containing only spaces
    def test_whitespace_author(self):
        self.assertEqual(checkAuthor("   "), "Unknown Author")

    # Test 5: Maximum allowed length (50)
    def test_maximum_length(self):
        author = "A" * 50
        self.assertEqual(checkAuthor(author), author)

    # Test 6: Author exceeding maximum length
    def test_exceeding_length(self):
        author = "A" * 51
        with self.assertRaises(WrongAuthorError):
            checkAuthor(author)

    # Test 7: Disallowed characters
    def test_invalid_characters(self):
        with self.assertRaises(WrongAuthorError):
            checkAuthor("J.K. R@wling")

    # Test 8: Numbers in author name
    def test_numbers_in_author(self):
        with self.assertRaises(WrongAuthorError):
            checkAuthor("John123")

    # Test 9: Integer instead of string
    def test_non_string_author(self):
        with self.assertRaises(WrongAuthorError):
            checkAuthor(123)

    # Test 10: None instead of string
    def test_none_author(self):
        with self.assertRaises(WrongAuthorError):
            checkAuthor(None)

if __name__ == "__main__":
    unittest.main()


