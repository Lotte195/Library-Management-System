import unittest

from exception import BookRemovalError, BookRetrivalError, searchError
from library import library

from books import Book



class TestSearchByYear(unittest.TestCase):
    def setUp(self):
        self.library=library()
        self.library.book_list =[ Book(1999, 1, 1,112, " first author", "book one"),
                                 Book(2000, 1, 2,113, "second author", "book two"),
                                 Book(2000, 1, 1,114, "third author", "book three")]



    def testExistingYear(self):
        actual_result = self.library.search_by_year(1999)
        expected = [self.library.book_list[0]]

        self.assertEqual(actual_result,expected)


    def MultipleBooksWithSameYear(self):
        actual_result = self.library.search_by_year(2000)
        expected = [self.library.book_list[1],self.library.book_list[2]]

        self.assertEqual(actual_result,expected)

    def testNonExistingYear(self):
        with self.assertRaises(searchError):
            self.library.search_by_year(199)

    def testWrongTypeInput(self):
        with self.assertRaises(searchError):
            self.library.search_by_year('twothousand')

    def empty_input(self):
        with self.assertRaises(searchError):
            self.library.search_by_year()




if __name__ == "__main__":
    unittest.main()

