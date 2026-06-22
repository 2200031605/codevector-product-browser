from faker import Faker
from app.database import SessionLocal
from app.models import Product
from datetime import datetime
import random

fake = Faker()

db = SessionLocal()

categories = [
    "Electronics",
    "Books",
    "Fashion",
    "Sports",
    "Home"
]

batch_size = 5000
total_records = 200000

for start in range(0, total_records, batch_size):

    products = []

    for _ in range(batch_size):
        products.append(
            Product(
                name=fake.word(),
                category=random.choice(categories),
                price=round(random.uniform(100, 10000), 2),
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
        )

    db.bulk_save_objects(products)
    db.commit()

    print(f"Inserted {start + batch_size}")

db.close()

print("Finished inserting 200000 products")