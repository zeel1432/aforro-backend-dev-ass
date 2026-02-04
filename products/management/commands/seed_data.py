from django.core.management.base import BaseCommand
from faker import Faker
import random

from products.models import Category, Product
from stores.models import Store, Inventory


class Command(BaseCommand):
    help = "Seed database with dummy data"

    def handle(self, *args, **kwargs):
        fake = Faker()

        self.stdout.write("Creating categories...")
        categories = []
        for _ in range(12):
            cat, _ = Category.objects.get_or_create(name=fake.unique.word())
            categories.append(cat)

        self.stdout.write("Creating products...")
        products = []
        for _ in range(1200):
            product = Product.objects.create(
                title=fake.unique.sentence(nb_words=3),
                description=fake.text(max_nb_chars=100),
                price=round(random.uniform(10, 2000), 2),
                category=random.choice(categories)
            )
            products.append(product)

        self.stdout.write("Creating stores...")
        stores = []
        for _ in range(25):
            store = Store.objects.create(
                name=fake.company(),
                location=fake.city()
            )
            stores.append(store)

        self.stdout.write("Creating inventory...")
        for store in stores:
            store_products = random.sample(products, 300)
            for product in store_products:
                Inventory.objects.create(
                    store=store,
                    product=product,
                    quantity=random.randint(0, 100)
                )

        self.stdout.write(self.style.SUCCESS("Database seeded successfully!"))
