# PurchaseNest — Django E-Commerce Application

A full-stack e-commerce web app built with **Django (MVT architecture)**.

---

## Features

- **Product Catalog** — Browse by category, search, filter by price, sort
- **Product Detail** — Image, pricing, stock status, customer reviews & ratings
- **Shopping Cart** — Session-based (guest) + user-linked; quantity update, remove
- **Checkout** — Shipping form, payment method selection (COD / Card / UPI)
- **Order Management** — Place, view, track, and cancel orders
- **User Auth** — Register, login, logout, profile management
- **Admin Panel** — Full product/category/order control at `/admin/`
- **Responsive Design** — Clean, modern UI with Fraunces + DM Sans typography

---

## Project Structure

```
ecommerce/          # Django project config (settings, urls, wsgi)
store/              # Products, categories, cart, reviews
accounts/           # Registration, login, profile
orders/             # Checkout, order tracking
templates/          # HTML templates (base + per-app)
static/             # CSS, JS, images
media/              # User-uploaded product images
db.sqlite3          # SQLite database (auto-created)
```

---

## Setup & Run

### 1. Install dependencies
```bash
pip install django pillow
```

### 2. Apply migrations
```bash
python manage.py migrate
```

### 3. (Optional) Seed sample data
```bash
python manage.py shell < seed.py
```

### 4. Run the server
```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000**

---

## Demo Credentials

| Role       | Username | Password  |
|------------|----------|-----------|
| Admin      | admin    | admin123  |
| Demo User  | demo     | demo123   |

Admin panel: **http://127.0.0.1:8000/admin/**

---

## Key URLs

| URL | Description |
|-----|-------------|
| `/` | Home page |
| `/products/` | All products (filter/search/sort) |
| `/products/<slug>/` | Product detail + reviews |
| `/cart/` | Shopping cart |
| `/orders/checkout/` | Checkout |
| `/orders/my-orders/` | Order history |
| `/accounts/register/` | Register |
| `/accounts/login/` | Login |
| `/accounts/profile/` | User profile |
| `/admin/` | Admin panel |

---

## Models

### `store` app
- **Category** — name, slug, description, image
- **Product** — name, slug, category, price, discount_price, stock, available, featured
- **Cart** — linked to user (auth) or session (guest)
- **CartItem** — product + quantity in a cart
- **Review** — user rating (1–5) + comment on a product

### `orders` app
- **Order** — shipping details, payment method, status, totals
- **OrderItem** — snapshot of product name/price at time of order

### Order Status Flow
`pending → confirmed → processing → shipped → delivered`  
(Cancellation allowed at `pending` or `confirmed`)

---

## Admin Capabilities

- Add/edit/delete categories and products
- Set featured products, manage stock, toggle availability
- View and update order status (bulk editable)
- Manage product images via media uploads

---

## Technical Notes

- **Cart persistence**: Guest carts use Django sessions; merged on login via shared session key → user account
- **Price snapshot**: `OrderItem` stores `product_name` and `price` at checkout time to preserve history even if the product is later deleted or repriced
- **Discount logic**: `Product.effective_price` returns `discount_price` if set, else `price`
- **Free shipping**: Applied automatically for orders ≥ ₹999
- **Context processor**: `cart_count` injected globally for navbar badge
