import unittest
from unittest.mock import patch

from app import app


class CounterTests(unittest.TestCase):
    @patch("app.cache.incr", return_value=3)
    def test_counter(self, increment):
        response = app.test_client().get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"visits": 3})
        increment.assert_called_once_with("visits")


if __name__ == "__main__":
    unittest.main()
