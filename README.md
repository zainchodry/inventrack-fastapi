# 📦 InvenTrack – Small Business Inventory API

InvenTrack is a lightweight ERP-style **Inventory Management API** built with **FastAPI**.
It helps small businesses track products, suppliers, stock levels, and receive low-stock alerts.

---

## 🚀 Features

* ✅ Product Management (CRUD)
* ✅ Supplier Management (CRUD)
* ✅ Stock Management (Add, Update, Reduce stock)
* ✅ Low-Stock Alerts (configurable threshold)
* ✅ Order Tracking (create, view, update supplier orders)
* ✅ JSON-based REST APIs (ready to test in Postman)

---

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **Database:** SQLite (via SQLAlchemy ORM)
* **Validation:** Pydantic
* **Testing:** Postman / cURL
* **Docs:** Auto-generated Swagger & ReDoc (`/docs`, `/redoc`)

---

## 📂 Project Structure

```
invenTrack/
│── app/
│   ├── main.py              # Entry point
│   ├── database.py          # DB connection setup
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── crud.py              # CRUD operations
│   ├── routes/
│   │   ├── products.py      # Product APIs
│   │   ├── suppliers.py     # Supplier APIs
│   │   ├── orders.py        # Order APIs
│   │   └── stock.py         # Stock APIs
│   └── utils.py             # Helper functions (e.g., low-stock alerts)
│
│── tests/                   # Test files
│── README.md                # Documentation
│── requirements.txt         # Dependencies
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/inventrack-fastapi.git
cd inventrack-fastapi
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run Server

```bash
uvicorn app.main:app --reload
```

### 5️⃣ API Docs

* Swagger UI → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* ReDoc → [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 📖 API Endpoints

### 🔹 Products

* `POST /products/` → Create product
* `GET /products/` → List all products
* `GET /products/{id}` → Get product details
* `PUT /products/{id}` → Update product
* `DELETE /products/{id}` → Delete product

### 🔹 Suppliers

* `POST /suppliers/` → Add supplier
* `GET /suppliers/` → List all suppliers
* `GET /suppliers/{id}` → Get supplier details
* `PUT /suppliers/{id}` → Update supplier
* `DELETE /suppliers/{id}` → Delete supplier

### 🔹 Stock

* `POST /stock/{product_id}/add` → Add stock
* `POST /stock/{product_id}/reduce` → Reduce stock
* `GET /stock/low` → Get low-stock alerts

### 🔹 Orders

* `POST /orders/` → Create supplier order
* `GET /orders/` → List all orders
* `GET /orders/{id}` → Get order details
* `PUT /orders/{id}` → Update order status
* `DELETE /orders/{id}` → Delete order

---

## 🧪 Example JSON Requests

### ➕ Create Product

```json
POST /products/
{
  "name": "Laptop",
  "description": "Dell XPS 13",
  "price": 1200,
  "quantity": 10,
  "low_stock_threshold": 5
}
```

### ➕ Add Supplier

```json
POST /suppliers/
{
  "name": "Tech Supplies Ltd",
  "email": "contact@techsupplies.com",
  "phone": "+1234567890"
}
```

### 📦 Create Order

```json
POST /orders/
{
  "supplier_id": 1,
  "product_id": 1,
  "quantity": 20,
  "status": "pending"
}
```

### ⚠️ Low Stock Alert

```json
GET /stock/low
[
  {
    "id": 1,
    "name": "Laptop",
    "quantity": 3,
    "low_stock_threshold": 5
  }
]
```

---

## 📝 Environment Variables

You can configure DB and other settings in `.env` file:

```
DATABASE_URL=sqlite:///./inventory.db
```

---

## ✅ Testing in Postman

1. Import `invenTrack.postman_collection.json` (provided in repo).
2. Run CRUD requests for Products, Suppliers, Orders.
3. Observe stock alerts in `/stock/low`.

---

## 🏗️ Future Enhancements

* 📊 Dashboard with analytics
* 🔑 JWT Authentication & Roles
* 🌐 Multi-warehouse support
* 📦 Barcode scanning integration

---

## 👨‍💻 Author

**InvenTrack API** – Made with ❤️ using FastAPI.
