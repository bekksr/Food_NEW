from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from .models import FoodItem, Restaurant


class FoodDeliveryApiTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username='demo', password='demo1234')
        self.restaurant = Restaurant.objects.create(
            owner=self.user,
            name='Green Bowl',
            category='Healthy',
            address='Satpayev 22',
        )
        self.food = FoodItem.objects.create(
            restaurant=self.restaurant,
            name='Chicken Bowl',
            description='Chicken and greens',
            price='2490.00',
        )

    def test_login_restaurant_list_and_order_flow(self):
        login_response = self.client.post('/api/auth/login/', {
            'username': 'demo',
            'password': 'demo1234',
        })
        self.assertEqual(login_response.status_code, 200)
        token = login_response.data['access']

        anonymous_response = self.client.get('/api/restaurants/')
        self.assertEqual(anonymous_response.status_code, 403)

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        restaurants_response = self.client.get('/api/restaurants/')
        self.assertEqual(restaurants_response.status_code, 200)
        self.assertEqual(restaurants_response.data[0]['name'], 'Green Bowl')

        order_response = self.client.post('/api/orders/', {
            'restaurant': self.restaurant.id,
            'delivery_address': 'KBTU',
            'payment_method': 'cash',
            'promo_code': '',
            'items': [
                {'food_item_id': self.food.id, 'quantity': 2},
            ],
        }, format='json')
        self.assertEqual(order_response.status_code, 201)
        self.assertEqual(order_response.data['total_price'], '4980.00')

# Create your tests here.
