import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import app as quote_app

class QuoteAppTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        quote_app.DB_PATH = Path(self.temp.name) / "test.db"
        quote_app.init_db()
        self.client = quote_app.app.test_client()

    def tearDown(self):
        self.temp.cleanup()

    @patch("app.requests.get")
    def test_fetch_and_save_quote(self, mocked_get):
        response = Mock()
        response.json.return_value = {"quote": "Keep going.", "author": "A. Writer"}
        response.raise_for_status.return_value = None
        mocked_get.return_value = response
        result = self.client.get("/api/quote")
        self.assertEqual(result.status_code, 200)
        self.assertEqual(result.json["quote"]["text"], "Keep going.")
        self.assertEqual(len(result.json["history"]), 1)
        mocked_get.assert_called_once()
        self.assertEqual(mocked_get.call_args.kwargs["timeout"], quote_app.TIMEOUT_SECONDS)

    @patch("app.requests.get")
    def test_duplicate_is_not_saved_twice(self, mocked_get):
        response = Mock()
        response.json.return_value = {"quote": "Same quote", "author": "Same author"}
        response.raise_for_status.return_value = None
        mocked_get.return_value = response
        self.client.get("/api/quote")
        self.client.get("/api/quote")
        self.assertEqual(len(self.client.get("/api/history").json), 1)

    @patch("app.requests.get", side_effect=quote_app.requests.Timeout("slow"))
    def test_api_failure_is_friendly(self, mocked_get):
        result = self.client.get("/api/quote")
        self.assertEqual(result.status_code, 502)
        self.assertIn("Please try again", result.json["error"])
        self.assertEqual(result.json["history"], [])

    @patch("app.requests.get")
    def test_invalid_payload_is_handled(self, mocked_get):
        response = Mock()
        response.json.return_value = {"quote": "", "author": ""}
        response.raise_for_status.return_value = None
        mocked_get.return_value = response
        result = self.client.get("/api/quote")
        self.assertEqual(result.status_code, 502)

if __name__ == "__main__":
    unittest.main(verbosity=2)
