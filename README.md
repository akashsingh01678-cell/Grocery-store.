# Grocery Store Management System

A full-stack grocery inventory and order management application with a Flask REST API, MySQL database, and a responsive browser-based dashboard.

## Features

- View products, units of measure, and orders
- Add and delete products
- Create orders with multiple product lines
- Track product categories, brands, variants, prices, and stock
- Search products and orders from the dashboard
- Dashboard summary for revenue, orders, products, and units of measure

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **Database:** MySQL
- **Python database driver:** `mysql-connector-python`

## Project Structure

| File | Description |
| --- | --- |
| `grocery_ui.html` | Full management dashboard |
| `index.html` | Lightweight dashboard |
| `app.js` | JavaScript API calls for `index.html` |
| `style.css` | Styles for `index.html` |
| `Sever.py` | Flask API server |
| `SQL_connection.py` | MySQL connection configuration |
| `Product_Dao.py` | Product database operations |
| `Orders_DAO.py` | Order database operations |
| `UMO_DAO.py` | Unit-of-measure database operations |

## Prerequisites

- Python 3.8 or newer
- MySQL or MariaDB
- A modern web browser

Install the Python dependency:

```bash
pip install Flask mysql-connector-python
```

## Database Setup

Create a database named `grocerystore`, plus the tables required by the application:

- `categories`
- `products`
- `product_variants`
- `uom`
- `orders`
- `order_details`

The application expects connections using the following MySQL settings:

```text
Host: localhost
User: root
Password: 12345678
Database: grocerystore
```

For a database with different credentials, update `SQL_connection.py`:

```python
mysql.connector.connect(
    user="root",
    password="12345678",
    database="grocerystore",
    connection_timeout=5
)
```

The repository does not currently include a SQL schema or seed script. Create the database tables before starting the API.

## Running the Application

1. Start MySQL and ensure the `grocerystore` database is available.
2. Start the Flask server:

```bash
python Sever.py
```

The API starts on `http://127.0.0.1:5000`.

3. Open `grocery_ui.html` in a browser. For a local HTTP server:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000/grocery_ui.html`.

## API Endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/getUOM` | List units of measure |
| `GET` | `/getProducts` | List active products and variants |
| `POST` | `/insertProduct` | Add a product and default variant |
| `POST` | `/deleteProduct` | Delete a product |
| `GET` | `/getAllOrders` | List orders and order details |
| `POST` | `/insertOrder` | Create an order |

Product and order inserts use form-encoded requests with a `data` field containing JSON.

Example product payload:

```json
{
  "name": "Potatoes",
  "category_id": 1,
  "description": "Fresh brown potatoes",
  "brand": "Local Farmers",
  "unit_type": "kg",
  "price": 40,
  "stock": 100
}
```

Example order payload:

```json
{
  "customer_name": "Customer name",
  "grand_total": 80,
  "order_details": [
    {
      "product_id": 1,
      "quantity": 2,
      "total_price": 80
    }
  ]
}
```

## Configuration Note

Database credentials are currently stored directly in `SQL_connection.py`. For production use, move them to environment variables and restrict MySQL access.
