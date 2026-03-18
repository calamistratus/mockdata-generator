from datetime import datetime, timezone

import time
from numpy import random
from sqlalchemy.orm import sessionmaker, Mapped, mapped_column, DeclarativeBase
from sqlalchemy import create_engine, TIMESTAMP, String, Float, BigInteger, Integer


class Base(DeclarativeBase):
    pass


class Sales(Base):
    __tablename__ = 'fact_sales'

    customer_id: Mapped[int] = mapped_column(BigInteger, nullable=False, primary_key=True)
    product_id: Mapped[int] = mapped_column(BigInteger, nullable=False, primary_key=True)
    placed_at: Mapped[TIMESTAMP] = mapped_column(TIMESTAMP(timezone=True), nullable=False, primary_key=True)
    qty: Mapped[int] = mapped_column(Integer, nullable=True)
    updated_at: Mapped[TIMESTAMP] = mapped_column(TIMESTAMP(timezone=True), nullable=True)

    __table_args__ = {
        "extend_existing": True
    }

class Customers(Base):
    __tablename__ = 'dim_customers'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=True)
    birth_date: Mapped[TIMESTAMP] = mapped_column(TIMESTAMP(timezone=True), nullable=True)
    country: Mapped[str] = mapped_column(String, nullable=True)
    updated_at: Mapped[TIMESTAMP] = mapped_column(TIMESTAMP(timezone=True), nullable=True)

    __table_args__ = {
        "extend_existing": True
    }


class Products(Base):
    __tablename__ = 'dim_products'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=True)
    company: Mapped[str] = mapped_column(String, nullable=True)
    price: Mapped[float] = mapped_column(Float, nullable=True)
    country: Mapped[str] = mapped_column(String, nullable=True)
    updated_at: Mapped[TIMESTAMP] = mapped_column(TIMESTAMP(timezone=True), nullable=True)

    __table_args__ = {
        "extend_existing": True
    }

prefixes = ['amazing', 'wonderful', 'horrible', 'fast', 'slow', 'stinky', 'rich', 'poor', 'cold', 'old', 'new']
product_names = ['vacuum', 'meat', 'onion', 'cabbage', 'fridge', 'ship', 'car', 'train', 'box', 'wire', 'toy', 'knife', 'pc']
company_names = ['toys_and_co', 'horns_and_hooves', 'farming_inc', 'pencils_and_so', 'lizard_society', 'kirdyk inc']
countries = ['russia', 'usa', 'uk', 'georgia', 'germany', 'france', 'egypt']
suffixes = ['Mk1', 'Mk2', 'Mk3', 'electric boogaloo', '3000', 'remade', 'sequel', 'refurbished']
customer_names = ['john', 'maxim', 'fred', 'karl', 'franz']


def main_fast():
    """Faster version using bulk insert for better performance"""
    print("Starting fast data generation...")
    url = r'postgresql+psycopg2://calamistratus:12345@oltp_db:5432/postgres'
    engine = create_engine(url)
    session = sessionmaker(engine)

    with session() as session:
        if session.query(Products).count() == 0:
            print("Generating 1000 products...")
            products_data = []
            for i in range(1000):
                products_data.append({
                    'id': i + 1,
                    'name': f"{random.choice(prefixes)} {random.choice(product_names)} {random.choice(suffixes)}",
                    'company': random.choice(company_names),
                    'price': round(random.uniform(10, 5000), 2),
                    'country': random.choice(countries),
                    'updated_at': datetime.now(timezone.utc)
                })
            session.bulk_insert_mappings(Products, products_data)
            session.commit()
            print(f"Added {len(products_data)} products")

        if session.query(Customers).count() == 0:
            print("Generating 100 customers...")
            customers_data = []
            for i in range(100):
                customers_data.append({
                    'id': i + 1,
                    'name': f"{random.choice(customer_names)}_{random.randint(1000, 9999)}",
                    'birth_date': datetime(random.randint(1950, 2005),
                                           random.randint(1, 12),
                                           random.randint(1, 28),
                                           tzinfo=timezone.utc),
                    'country': random.choice(countries),
                    'updated_at': datetime.now(timezone.utc)
                })
            session.bulk_insert_mappings(Customers, customers_data)
            session.commit()
            print(f"Added {len(customers_data)} customers")

        customer_ids = [c[0] for c in session.query(Customers.id).all()]
        product_ids = [p[0] for p in session.query(Products.id).all()]

        while True:
            batch_size = random.randint(1, 15)
            sales_data = []

            for _ in range(batch_size):
                sales_data.append({
                    'customer_id': int(random.choice(customer_ids)),
                    'product_id': int(random.choice(product_ids)),
                    'qty': int(random.randint(1, 100)),
                    'placed_at': datetime.now(timezone.utc),
                    'updated_at': datetime.now(timezone.utc)
                })

            session.bulk_insert_mappings(Sales, sales_data)
            session.commit()
            time.sleep(1)
            print(f'Generated {batch_size} sale rows')

if __name__ == "__main__":
    main_fast()