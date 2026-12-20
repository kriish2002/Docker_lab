import unittest
from app import response

class ApiTests(unittest.TestCase):
    def test_health(self): self.assertEqual(response('/health'), (200, {'status': 'ok'}))
    def test_home(self): self.assertEqual(response('/')[0], 200)
    def test_missing(self): self.assertEqual(response('/missing')[0], 404)
    def test_query_string(self): self.assertEqual(response('/health?check=1'), (200, {'status': 'ok'}))
