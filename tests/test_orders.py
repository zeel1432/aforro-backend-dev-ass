from django.test import TestCase
from stores.models import Store, Inventory
from products.models import Product, Category
from orders.services import create_order


class OrderServiceTests(TestCase):

    def setUp(self):
        self.category = Category.objects.create(name="Electronics")
        self.product = Product.objects.create(title="Phone", price=500, category=self.category)
        self.store = Store.objects.create(name="Main", location="City")
        Inventory.objects.create(store=self.store, product=self.product, quantity=10)

    def test_order_confirms_when_stock_available(self):
        order = create_order(self.store, [
            {"product_id": self.product.id, "quantity": 2}
        ])

        self.assertEqual(order.status, "CONFIRMED")
        self.assertEqual(order.items.count(), 1)

    def test_order_rejected_when_insufficient_stock(self):
        order = create_order(self.store, [
            {"product_id": self.product.id, "quantity": 20}
        ])

        self.assertEqual(order.status, "REJECTED")

