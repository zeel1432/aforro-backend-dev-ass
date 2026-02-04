from rest_framework.test import APITestCase
from products.models import Product, Category


class SearchAPITest(APITestCase):

    def setUp(self):
        cat = Category.objects.create(name="Electronics")
        Product.objects.create(title="iPhone", price=900, category=cat)

    def test_search_returns_results(self):
        response = self.client.get("/api/search/products/?q=iphone")
        self.assertEqual(response.status_code, 200)
        self.assertGreater(len(response.data["results"]), 0)
