# CodeVector Product Browser

## Overview

Backend service built using FastAPI and PostgreSQL to browse 200,000 products with efficient cursor-based pagination and category filtering.

## Tech Stack

- FastAPI
- PostgreSQL (Neon)
- SQLAlchemy
- Python
- Render

## Database Schema

Products table:

- id (Primary Key)
- name
- category
- price
- created_at
- updated_at

## Setup Instructions

1. Clone repository

```bash
git clone https://github.com/2200031605/codevector-product-browser.git
cd codevector-product-browser
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Create .env file

```env
DATABASE_URL=your_postgresql_connection_string
```

4. Run application

```bash
uvicorn app.main:app --reload
```

## Seed Data

Generate 200,000 products:

```bash
python scripts/seed.py
```

## API Endpoints

### Get Products

```http
GET /products
```

Query Parameters:

- limit
- category
- cursor_updated_at
- cursor_id

### Examples

```http
GET /products
```

```http
GET /products?category=Books
```

```http
GET /products?cursor_updated_at=2026-06-22%2009:43:47.254473&cursor_id=199981
```

## Why Cursor Pagination?

Offset pagination becomes slower as data grows and can produce inconsistent results when records are inserted or updated while users browse.

Cursor pagination:

- Fast on large datasets
- Uses indexed columns
- Avoids duplicates
- Prevents missing records
- Maintains stable ordering

## Performance Optimizations

Created composite index:

```sql
CREATE INDEX idx_products_updated
ON products(updated_at DESC, id DESC);
```

This supports efficient cursor-based queries.

## Deployment

Backend URL:

https://codevector-product-browser-cv2n.onrender.com

API Docs:

https://codevector-product-browser-cv2n.onrender.com/docs

## Assignment Completion Status

### Completed

- FastAPI backend
- PostgreSQL database
- 200,000 seeded products
- Category filtering
- Cursor-based pagination
- Composite indexing
- Neon database hosting
- Render deployment
- Public API endpoints

## Future Improvements

- Add frontend UI
- Add automated tests
- Add caching layer
- Add monitoring and metrics

## AI Usage

AI was used for:
- FastAPI boilerplate guidance
- SQLAlchemy troubleshooting
- Deployment assistance

All code was reviewed, tested, and understood before submission.