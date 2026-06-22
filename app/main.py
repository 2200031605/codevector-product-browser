from fastapi import FastAPI, Query
from sqlalchemy import desc, and_, or_

from app.database import engine, Base, SessionLocal
from app.models import Product

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Backend is running"}


@app.get("/products")
def get_products(
    limit: int = 20,
    category: str = None,
    cursor_updated_at: str = None,
    cursor_id: int = None
):
    db = SessionLocal()

    query = db.query(Product)

    if category:
        query = query.filter(Product.category == category)

    query = query.order_by(
        desc(Product.updated_at),
        desc(Product.id)
    )

    if cursor_updated_at and cursor_id:

        query = query.filter(
            or_(
                Product.updated_at < cursor_updated_at,
                and_(
                    Product.updated_at == cursor_updated_at,
                    Product.id < cursor_id
                )
            )
        )

    products = query.limit(limit).all()

    next_cursor = None

    if products:
        last = products[-1]

        next_cursor = {
            "cursor_updated_at": str(last.updated_at),
            "cursor_id": last.id
        }

    result = []

    for p in products:
        result.append({
            "id": p.id,
            "name": p.name,
            "category": p.category,
            "price": p.price,
            "updated_at": str(p.updated_at)
        })

    db.close()

    return {
        "products": result,
        "next_cursor": next_cursor
    }