# Food Delivery App

Food Delivery App is a full-stack web application for browsing restaurants, viewing food items with photos, adding meals to a cart, applying promo codes, choosing delivery/payment details, placing orders, and checking order history.

## Team Members

- Bekarys - FullStack
- Alizhan - FullStack
- Ayan - FullStack

## Tech Stack

- Frontend: Angular
- Backend: Django REST Framework
- Auth: JWT-style Bearer authentication
- Database: SQLite for local development

## Project Structure

```text
food-delivery-final/
  backend/
    api/
    config/
    manage.py
    requirements.txt
  frontend/
    src/app/
    package.json
  postman/
    FoodDelivery.postman_collection.json
```

## Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Demo user account:

```text
username: demo
password: demo1234
```

Demo admin account:

```text
username: admin
password: admin1234
```

Promocodes:

```text
KBTU10
WELCOME15
```

Backend URL:

```text
http://127.0.0.1:8000/api/
```

## Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend URL:

```text
http://localhost:4200/
```

## Requirements Coverage

- Angular interfaces and services: `src/app/core/models.ts`, `src/app/core/food.service.ts`, `src/app/core/auth.service.ts`
- API click events: login, register, refresh/search restaurants, create restaurant, delete restaurant, open menu, add food, place order, refresh/cancel orders
- `[(ngModel)]` form controls: login fields, search, promo code, restaurant form, food form, delivery address, payment method
- Routing: `/login`, `/restaurants`, `/cart`, `/history`
- Angular control flow: `@for` and `@if` are used in page templates
- JWT auth: `src/app/auth.interceptor.ts`, login page, logout button
- Graceful errors: API errors are shown in page error panels
- User roles: normal users can order food; admins can create/delete restaurants, add food, and view all orders
- Authentication gate: the app opens on login/register first, and restaurants/cart/history are protected by Angular route guards
- Checkout modal: address, payment method, and promo code are collected before order creation
- Order history: orders open into a detail card with items, payment, address, total, and an estimated delivery timer
- Search: restaurant search also matches dish names/descriptions, so queries like `pizza` return restaurants such as Fire Pizza, Dodo Pizza, and Del Papa
- Demo data: seed command creates 6 restaurants and 33 dishes with photos/descriptions
- Django models: `Restaurant`, `FoodItem`, `Order`, `OrderItem`, `PromoCode`
- Foreign keys: restaurant owner, food restaurant, order user, order restaurant, order items
- Serializers: `RegisterSerializer`, `LoginSerializer`, `OrderItemInputSerializer`, `PromoCodeSerializer`, `RestaurantSerializer`, `FoodItemSerializer`, `OrderSerializer`
- Views: auth FBVs plus APIView classes for restaurants, foods, and orders
- CRUD: full CRUD for `Restaurant`
- Authenticated user linking: restaurants and orders are linked to `request.user`
- CORS: configured for Angular dev server
- Postman: collection is included in `postman/`

## Main API Endpoints

- `POST /api/auth/register/`
- `POST /api/auth/login/`
- `POST /api/auth/logout/`
- `POST /api/promos/validate/`
- `GET /api/restaurants/`
- `POST /api/restaurants/`
- `GET /api/restaurants/<id>/`
- `PUT /api/restaurants/<id>/`
- `PATCH /api/restaurants/<id>/`
- `DELETE /api/restaurants/<id>/`
- `GET /api/restaurants/<id>/foods/`
- `POST /api/restaurants/<id>/foods/`
- `GET /api/orders/`
- `POST /api/orders/`
- `GET /api/orders/<id>/`
- `DELETE /api/orders/<id>/`
