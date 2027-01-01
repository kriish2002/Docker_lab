import os
import unittest
from unittest.mock import patch, MagicMock

import mysql.connector
from app import app


class HealthTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    @patch("app.mysql.connector.connect")
    def test_liveness_does_not_use_database(self, connect):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["Cache-Control"], "no-store")
        connect.assert_not_called()

    @patch.dict(os.environ, {"DB_USER": "lab", "DB_PASSWORD": "test-only", "DB_NAME": "lab"})
    @patch("app.mysql.connector.connect")
    def test_ready(self, connect):
        db = MagicMock()
        connect.return_value = db
        db.cursor.return_value.fetchone.return_value = (1,)
        response = self.client.get("/ready")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["Cache-Control"], "no-store")
        db.cursor.return_value.execute.assert_called_once_with("SELECT 1")
        db.cursor.return_value.close.assert_called_once()
        db.close.assert_called_once()

    @patch.dict(os.environ, {"DB_USER": "lab", "DB_PASSWORD": "test-only", "DB_NAME": "lab"})
    @patch("app.mysql.connector.connect", side_effect=mysql.connector.Error("unavailable"))
    def test_unready(self, connect):
        response = self.client.get("/ready")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.headers["Cache-Control"], "no-store")
        self.assertEqual(self.client.get("/").status_code, 503)


if __name__ == "__main__":
    unittest.main()
