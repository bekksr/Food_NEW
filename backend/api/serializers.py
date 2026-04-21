from django.contrib.auth import authenticate, get_user_model
from rest_framework import serializers

from .models import FoodItem, Order, OrderItem, PromoCode, Restaurant


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True, min_length=4)

    def validate_username(self, value):
        User = get_user_model()
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError('Username is already taken.')
        return value

    def create(self, validated_data):
        User = get_user_model()
        return User.objects.create_user(**validated_data)


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(
            username=attrs.get('username'),
            password=attrs.get('password'),
        )
        if not user:
            raise serializers.ValidationError('Invalid username or password.')
        attrs['user'] = user
        return attrs


class OrderItemInputSerializer(serializers.Serializer):
    food_item_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)


class PromoCodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PromoCode
        fields = ['code', 'description', 'discount_percent', 'min_order_amount', 'is_active']


class FoodItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodItem
        fields = ['id', 'restaurant', 'name', 'description', 'image_url', 'price', 'is_available']
        read_only_fields = ['restaurant']


class RestaurantSerializer(serializers.ModelSerializer):
    foods = FoodItemSerializer(many=True, read_only=True)
    owner_username = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Restaurant
        fields = [
            'id',
            'owner_username',
            'name',
            'category',
            'address',
            'description',
            'image_url',
            'rating',
            'is_active',
            'created_at',
            'foods',
        ]
        read_only_fields = ['owner_username', 'created_at']


class OrderItemSerializer(serializers.ModelSerializer):
    food_name = serializers.CharField(source='food_item.name', read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'food_item', 'food_name', 'quantity', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    restaurant_name = serializers.CharField(source='restaurant.name', read_only=True)
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'username',
            'restaurant',
            'restaurant_name',
            'status',
            'delivery_address',
            'payment_method',
            'promo_code',
            'subtotal_price',
            'discount_amount',
            'total_price',
            'created_at',
            'items',
        ]
        read_only_fields = [
            'username',
            'status',
            'subtotal_price',
            'discount_amount',
            'total_price',
            'created_at',
            'items',
        ]
