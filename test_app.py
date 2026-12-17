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
    def test_category(self):
        self.assertEqual(len(self.client.get('/api/catalog?category=Government').json['datasets']),1)
    def test_combined_filters(self):
        self.assertEqual(self.client.get('/api/catalog?q=construction&category=Government').json['datasets'],[])
    def test_long_filter(self):
        self.assertEqual(self.client.get('/api/catalog?q='+'x'*201).status_code,400)
    def test_sql_literal(self):
        self.assertEqual(self.client.get('/api/catalog',query_string={'q':"' OR 1=1 --"}).json['datasets'],[])
if __name__=='__main__': unittest.main()
