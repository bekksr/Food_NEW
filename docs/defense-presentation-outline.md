# Defense Presentation Outline

## Slide 1: Project Overview

Food Delivery App lets users log in, browse restaurants, inspect menus, add food to a cart, place orders, and view order history.

Team:

- Bekarys - FullStack
- Alizhan - FullStack
- Ayan - FullStack

## Slide 2: Frontend Requirements

- Angular routes: Login, Restaurants, Cart, History
- Services with HttpClient: AuthService and FoodService
- JWT interceptor adds Bearer token to protected API calls
- Forms use `[(ngModel)]`
- Templates use `@if` and `@for`
- API errors are shown to the user

## Slide 3: Backend Requirements

- Django REST Framework API
- Models: Restaurant, FoodItem, Order, OrderItem
- Foreign keys connect users, restaurants, foods, and orders
- Serializer and ModelSerializer examples
- FBV auth endpoints and APIView resource endpoints
- Restaurant has full CRUD

## Slide 4: Demo Flow

- Start backend and frontend
- Login with `demo / demo1234`
- Browse restaurants and open menu
- Add food to cart
- Place order
- Show order history and Postman collection
