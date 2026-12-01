import unittest
from books import Book
from library import library
from exception import searchError


class Testing(unittest.TestCase):
    def setUp(self):
        self.lib = library()
        self.lib.book_list = [
            Book(2012, 8, 2, author="Sarah J. Maas", title="Throne of Glass"),
            Book(2002, 9, 12, author="Haruki Murakami", title="Kafka on the Shore"),
            Book(2018, 5, 1, author="R. F. Kuang", title="The Poppy War"),
        ]

    def test_correct_input(self):
        real_result = self.lib.search_by_title('Throne of Glass')
        expected_result = [self.lib.book_list[0]]
        self.assertEqual(expected_result, real_result)

    def test_incorrect_input(self):
        with self.assertRaises(searchError):
            self.lib.search_by_title('Thron of Glass')

    def test_no_input(self):
        with self.assertRaises(searchError):
            self.lib.search_by_title("")

    def test_case_sensitivity(self):
        real_result = self.lib.search_by_title('throne of glass')
        expected_result = [self.lib.book_list[0]]
        self.assertEqual(expected_result, real_result)

    def test_no_result(self):
        with self.assertRaises(searchError):
            self.lib.search_by_title('The Great Gatsby')


if __name__ == "__main__":
    unittest.main()