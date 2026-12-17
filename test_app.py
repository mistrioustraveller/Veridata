import unittest
from app import app
class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.client=app.test_client()
    def test_catalog(self):
        self.assertEqual(len(self.client.get('/api/catalog').json['datasets']),4)
    def test_search(self):
        self.assertEqual(len(self.client.get('/api/catalog?q=construction').json['datasets']),1)
    def test_empty(self):
        self.assertEqual(self.client.get('/api/catalog?q=unknown').json['datasets'],[])
    def test_home(self):
        self.assertEqual(self.client.get('/').status_code,200)
    def test_health(self):
        self.assertEqual(self.client.get('/health').json['status'],'ok')
if __name__=='__main__': unittest.main()
