
import unittest
from app import app, load_clubs, search_clubs, filter_clubs


class TestBoilerClubs(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()
        self.clubs = load_clubs()

    def test_load_clubs(self):
        self.assertEqual(len(self.clubs), 10)

    def test_homepage(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"BoilerClubs", response.data)

    def test_search(self):
        results = search_clubs(self.clubs, "Hackers")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Purdue Hackers")

    def test_case_insensitive_search(self):
        results = search_clubs(self.clubs, "HACKERS")
        self.assertEqual(len(results), 1)

    def test_empty_search(self):
        results = search_clubs(self.clubs, "")
        self.assertEqual(len(results), 10)

    def test_no_matching_clubs(self):
        results = search_clubs(self.clubs, "xyz123")
        self.assertEqual(len(results), 0)

    def test_category_filter(self):
        results = filter_clubs(self.clubs, "Engineering")
        self.assertEqual(len(results), 3)

    def test_all_categories(self):
        results = filter_clubs(self.clubs, "")
        self.assertEqual(len(results), 10)

    def test_combined_search_and_filter(self):
        results = search_clubs(self.clubs, "Purdue")
        results = filter_clubs(results, "Engineering")
        self.assertEqual(len(results), 2)

    def test_search_route(self):
        response = self.client.get(
            "/?search=Hackers&category=Technology"
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Purdue Hackers", response.data)
        self.assertNotIn(b"Purdue Solar Racing", response.data)


if __name__ == "__main__":
    unittest.main()
