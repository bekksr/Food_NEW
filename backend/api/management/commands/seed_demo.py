from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from api.models import FoodItem, PromoCode, Restaurant


class Command(BaseCommand):
    help = 'Create demo user, restaurants, and food items for defense.'

    def handle(self, *args, **options):
        User = get_user_model()
        user, _ = User.objects.get_or_create(username='demo', defaults={'email': 'demo@example.com'})
        user.set_password('demo1234')
        user.is_staff = False
        user.save()

        admin, _ = User.objects.get_or_create(username='admin', defaults={'email': 'admin@example.com'})
        admin.set_password('admin1234')
        admin.is_staff = True
        admin.is_superuser = True
        admin.save()

        data = [
            {
                'name': 'Green Bowl',
                'category': 'Healthy',
                'address': 'Satpayev 22, Almaty',
                'description': 'Fresh bowls, salads, and light campus lunches.',
                'image_url': 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=900&q=80',
                'rating': '4.8',
                'foods': [
                    (
                        'Chicken Caesar Bowl',
                        'Grilled chicken, greens, parmesan, house sauce',
                        'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=900&q=80',
                        '2490.00',
                    ),
                    (
                        'Avocado Toast',
                        'Sourdough, avocado, egg, herbs',
                        'https://images.unsplash.com/photo-1525351484163-7529414344d8?auto=format&fit=crop&w=900&q=80',
                        '1890.00',
                    ),
                    (
                        'Quinoa Power Salad',
                        'Quinoa, cherry tomatoes, chickpeas, greens, lemon dressing',
                        'https://images.unsplash.com/photo-1505253716362-afaea1d3d1af?auto=format&fit=crop&w=900&q=80',
                        '2290.00',
                    ),
                    (
                        'Tuna Poke Bowl',
                        'Rice, tuna, avocado, edamame, sesame soy sauce',
                        'https://images.unsplash.com/photo-1543339308-43e59d6b73a6?auto=format&fit=crop&w=900&q=80',
                        '3290.00',
                    ),
                    (
                        'Berry Yogurt Bowl',
                        'Greek yogurt, granola, berries, honey',
                        'https://images.unsplash.com/photo-1511690743698-d9d85f2fbf38?auto=format&fit=crop&w=900&q=80',
                        '1690.00',
                    ),
                    (
                        'Turkey Fitness Wrap',
                        'Turkey, lettuce, tomato, light sauce in tortilla',
                        'https://images.unsplash.com/photo-1626700051175-6818013e1d4f?auto=format&fit=crop&w=900&q=80',
                        '2190.00',
                    ),
                ],
            },
            {
                'name': 'Fire Pizza',
                'category': 'Pizza',
                'address': 'Tole Bi 59, Almaty',
                'description': 'Wood-fired pizza with big slices and fast delivery.',
                'image_url': 'https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&w=900&q=80',
                'rating': '4.6',
                'foods': [
                    (
                        'Pepperoni Classic',
                        'Mozzarella, pepperoni, tomato sauce',
                        'https://images.unsplash.com/photo-1628840042765-356cda07504e?auto=format&fit=crop&w=900&q=80',
                        '3190.00',
                    ),
                    (
                        'Four Cheese',
                        'Mozzarella, parmesan, dorblu, cheddar',
                        'https://images.unsplash.com/photo-1594007654729-407eedc4be65?auto=format&fit=crop&w=900&q=80',
                        '3390.00',
                    ),
                    (
                        'Dodo Style BBQ Pizza',
                        'Chicken, BBQ sauce, mozzarella, red onion, sweet corn',
                        'https://images.unsplash.com/photo-1601924582970-9238bcb495d9?auto=format&fit=crop&w=900&q=80',
                        '3590.00',
                    ),
                    (
                        'Del Papa Margherita',
                        'Tomato sauce, mozzarella, basil, olive oil',
                        'https://images.unsplash.com/photo-1574071318508-1cdbab80d002?auto=format&fit=crop&w=900&q=80',
                        '2890.00',
                    ),
                    (
                        'Spicy Chicken Pizza',
                        'Chicken, jalapeno, mozzarella, spicy tomato sauce',
                        'https://images.unsplash.com/photo-1548369937-47519962c11a?auto=format&fit=crop&w=900&q=80',
                        '3490.00',
                    ),
                    (
                        'Mushroom Truffle Pizza',
                        'Mushrooms, cream sauce, mozzarella, truffle oil',
                        'https://images.unsplash.com/photo-1593560708920-61dd98c46a4e?auto=format&fit=crop&w=900&q=80',
                        '3790.00',
                    ),
                    (
                        'Hawaiian Pizza',
                        'Chicken ham, pineapple, mozzarella, tomato sauce',
                        'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=900&q=80',
                        '3290.00',
                    ),
                ],
            },
            {
                'name': 'Nomad Burger',
                'category': 'Burgers',
                'address': 'Abylai Khan 90, Almaty',
                'description': 'Juicy burgers, crispy sides, and late-night comfort food.',
                'image_url': 'https://images.unsplash.com/photo-1550547660-d9450f859349?auto=format&fit=crop&w=900&q=80',
                'rating': '4.7',
                'foods': [
                    (
                        'Steppe Burger',
                        'Beef patty, cheddar, pickles, signature sauce',
                        'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=900&q=80',
                        '2790.00',
                    ),
                    (
                        'Crispy Fries',
                        'Golden fries with garlic dip',
                        'https://images.unsplash.com/photo-1573080496219-bb080dd4f877?auto=format&fit=crop&w=900&q=80',
                        '990.00',
                    ),
                    (
                        'Bahandi Double Burger',
                        'Double beef patty, cheese, pickles, burger sauce',
                        'https://images.unsplash.com/photo-1551782450-a2132b4ba21d?auto=format&fit=crop&w=900&q=80',
                        '3490.00',
                    ),
                    (
                        'Chicken Ranch Burger',
                        'Crispy chicken, ranch sauce, lettuce, tomato',
                        'https://images.unsplash.com/photo-1606755962773-d324e0a13086?auto=format&fit=crop&w=900&q=80',
                        '2590.00',
                    ),
                    (
                        'Cheese Smash Burger',
                        'Smashed beef patty, cheddar, caramelized onion',
                        'https://images.unsplash.com/photo-1594212699903-ec8a3eca50f5?auto=format&fit=crop&w=900&q=80',
                        '2990.00',
                    ),
                    (
                        'Loaded Nacho Fries',
                        'Fries, cheese sauce, jalapeno, beef crumbs',
                        'https://images.unsplash.com/photo-1639024471283-03518883512d?auto=format&fit=crop&w=900&q=80',
                        '1890.00',
                    ),
                ],
            },
            {
                'name': 'Dodo Pizza',
                'category': 'Pizza',
                'address': 'Dostyk 42, Almaty',
                'description': 'Popular pizza chain with family combos and quick delivery.',
                'image_url': 'https://images.unsplash.com/photo-1579751626657-72bc17010498?auto=format&fit=crop&w=900&q=80',
                'rating': '4.7',
                'foods': [
                    (
                        'Dodo Mix Pizza',
                        'Pepperoni, chicken, tomatoes, mozzarella, signature sauce',
                        'https://images.unsplash.com/photo-1595854341625-f33ee10dbf94?auto=format&fit=crop&w=900&q=80',
                        '3990.00',
                    ),
                    (
                        'Chicken Ranch Pizza',
                        'Chicken, ranch sauce, tomatoes, mozzarella',
                        'https://images.unsplash.com/photo-1600628421055-4d30de868b8f?auto=format&fit=crop&w=900&q=80',
                        '3690.00',
                    ),
                    (
                        'Carbonara Pizza',
                        'Cream sauce, chicken ham, mushrooms, parmesan',
                        'https://images.unsplash.com/photo-1613564834361-9436948817d1?auto=format&fit=crop&w=900&q=80',
                        '3790.00',
                    ),
                    (
                        'Cheesy Dodo Sticks',
                        'Baked dough sticks with mozzarella and garlic sauce',
                        'https://images.unsplash.com/photo-1633436375153-d7045cb93e38?auto=format&fit=crop&w=900&q=80',
                        '1490.00',
                    ),
                ],
            },
            {
                'name': 'Del Papa',
                'category': 'Italian',
                'address': 'Abay 77, Almaty',
                'description': 'Italian restaurant with pizza, pasta, and cozy dinners.',
                'image_url': 'https://images.unsplash.com/photo-1552566626-52f8b828add9?auto=format&fit=crop&w=900&q=80',
                'rating': '4.8',
                'foods': [
                    (
                        'Del Papa Pepperoni',
                        'Classic pepperoni pizza with mozzarella and tomato sauce',
                        'https://images.unsplash.com/photo-1595708684082-a173bb3a06c5?auto=format&fit=crop&w=900&q=80',
                        '3890.00',
                    ),
                    (
                        'Pasta Alfredo',
                        'Fettuccine, creamy sauce, parmesan, chicken',
                        'https://images.unsplash.com/photo-1645112411341-6c4fd023882c?auto=format&fit=crop&w=900&q=80',
                        '3290.00',
                    ),
                    (
                        'Lasagna Bolognese',
                        'Layered pasta with beef sauce and bechamel',
                        'https://images.unsplash.com/photo-1621510456681-2330135e5871?auto=format&fit=crop&w=900&q=80',
                        '3490.00',
                    ),
                    (
                        'Tiramisu Cup',
                        'Coffee dessert with mascarpone cream',
                        'https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?auto=format&fit=crop&w=900&q=80',
                        '1790.00',
                    ),
                ],
            },
            {
                'name': 'Sakura Sushi',
                'category': 'Japanese',
                'address': 'Nazarbayev 114, Almaty',
                'description': 'Sushi rolls, warm bowls, and clean Japanese flavors.',
                'image_url': 'https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&w=900&q=80',
                'rating': '4.9',
                'foods': [
                    (
                        'Salmon Roll',
                        'Salmon, rice, nori, cucumber, cream cheese',
                        'https://images.unsplash.com/photo-1553621042-f6e147245754?auto=format&fit=crop&w=900&q=80',
                        '2990.00',
                    ),
                    (
                        'Teriyaki Chicken',
                        'Rice bowl with glazed chicken and sesame',
                        'https://images.unsplash.com/photo-1546069901-d5bfd2cbfb1f?auto=format&fit=crop&w=900&q=80',
                        '2590.00',
                    ),
                    (
                        'Philadelphia Roll',
                        'Salmon, cream cheese, cucumber, rice, nori',
                        'https://images.unsplash.com/photo-1611143669185-af224c5e3252?auto=format&fit=crop&w=900&q=80',
                        '3290.00',
                    ),
                    (
                        'Tempura Shrimp Roll',
                        'Shrimp tempura, avocado, spicy mayo',
                        'https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?auto=format&fit=crop&w=900&q=80',
                        '3190.00',
                    ),
                    (
                        'Beef Ramen',
                        'Noodles, beef broth, egg, scallions',
                        'https://images.unsplash.com/photo-1569718212165-3a8278d5f624?auto=format&fit=crop&w=900&q=80',
                        '2890.00',
                    ),
                    (
                        'Gyoza Set',
                        'Pan-fried dumplings with soy dipping sauce',
                        'https://images.unsplash.com/photo-1496116218417-1a781b1c416c?auto=format&fit=crop&w=900&q=80',
                        '1990.00',
                    ),
                ],
            },
        ]

        for restaurant_data in data:
            foods = restaurant_data.pop('foods')
            restaurant, _ = Restaurant.objects.get_or_create(
                name=restaurant_data['name'],
                defaults={**restaurant_data, 'owner': admin},
            )
            for field, value in restaurant_data.items():
                setattr(restaurant, field, value)
            restaurant.owner = admin
            restaurant.save()

            for name, description, image_url, price in foods:
                FoodItem.objects.get_or_create(
                    restaurant=restaurant,
                    name=name,
                    defaults={'description': description, 'image_url': image_url, 'price': price},
                )
                FoodItem.objects.filter(restaurant=restaurant, name=name).update(
                    description=description,
                    image_url=image_url,
                    price=price,
                )

        PromoCode.objects.update_or_create(
            code='KBTU10',
            defaults={
                'description': '10% discount for KBTU students',
                'discount_percent': 10,
                'min_order_amount': '2000.00',
                'is_active': True,
            },
        )
        PromoCode.objects.update_or_create(
            code='WELCOME15',
            defaults={
                'description': '15% discount for first demo order',
                'discount_percent': 15,
                'min_order_amount': '3000.00',
                'is_active': True,
            },
        )

        self.stdout.write(self.style.SUCCESS('Demo data ready. User: demo / demo1234, Admin: admin / admin1234'))
