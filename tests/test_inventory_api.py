from django.urls import reverse
from rest_framework.test import APITestCase
from stores.models import Store, Inventory
from products.models import Product, Category


class InventoryAPITest(APITestCase):

    def setUp(self):
        cat = Category.objects.create(name="Electronics")
        self.product = Product.objects.create(title="Phone", price=500, category=cat)
        self.store = Store.objects.create(name="Main", location="City")
        Inventory.objects.create(store=self.store, product=self.product, quantity=5)

    def test_inventory_list(self):
        url = f"/api/stores/{self.store.id}/inventory/"
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
