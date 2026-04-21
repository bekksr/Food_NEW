from decimal import Decimal

from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .authentication import blacklist_token, create_access_token
from .models import FoodItem, Order, OrderItem, PromoCode, Restaurant
from .serializers import (
    FoodItemSerializer,
    LoginSerializer,
    OrderItemInputSerializer,
    OrderSerializer,
    RegisterSerializer,
    RestaurantSerializer,
)


@api_view(['POST'])
def register_view(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    return Response(
        {
            'access': create_access_token(user),
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'is_admin': user.is_staff,
            },
        },
        status=status.HTTP_201_CREATED,
    )


@api_view(['POST'])
def login_view(request):
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.validated_data['user']
    return Response(
        {
            'access': create_access_token(user),
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'is_admin': user.is_staff,
            },
        }
    )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    token = request.auth
    if token:
        blacklist_token(token)
    return Response({'detail': 'Logged out successfully.'})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me_view(request):
    return Response(
        {
            'id': request.user.id,
            'username': request.user.username,
            'email': request.user.email,
            'is_admin': request.user.is_staff,
        }
    )


@api_view(['POST'])
def validate_promo_view(request):
    code = str(request.data.get('code', '')).strip().upper()
    subtotal = Decimal(str(request.data.get('subtotal', '0') or '0'))
    promo = get_object_or_404(PromoCode, code=code, is_active=True)

    if subtotal < promo.min_order_amount:
        return Response(
            {'detail': f'Minimum order amount is {promo.min_order_amount} KZT.'},
            status=status.HTTP_400_BAD_REQUEST,
        )

    discount = subtotal * Decimal(promo.discount_percent) / Decimal('100')
    return Response(
        {
            'code': promo.code,
            'description': promo.description,
            'discount_percent': promo.discount_percent,
            'discount_amount': discount.quantize(Decimal('0.01')),
        }
    )


class RestaurantListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = Restaurant.objects if request.user.is_authenticated and request.user.is_staff else Restaurant.active
        restaurants = queryset.prefetch_related('foods').select_related('owner')
        search = request.query_params.get('search')
        if search:
            restaurants = restaurants.filter(
                Q(name__icontains=search)
                | Q(category__icontains=search)
                | Q(foods__name__icontains=search)
                | Q(foods__description__icontains=search)
            ).distinct()
        serializer = RestaurantSerializer(restaurants, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_staff:
            return Response({'detail': 'Admin access required.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = RestaurantSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        restaurant = serializer.save(owner=request.user)
        return Response(RestaurantSerializer(restaurant).data, status=status.HTTP_201_CREATED)


class RestaurantDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        restaurant = get_object_or_404(Restaurant.objects.prefetch_related('foods'), pk=pk)
        return Response(RestaurantSerializer(restaurant).data)

    def put(self, request, pk):
        return self._update(request, pk, partial=False)

    def patch(self, request, pk):
        return self._update(request, pk, partial=True)

    def delete(self, request, pk):
        restaurant = get_object_or_404(Restaurant, pk=pk)
        if not request.user.is_staff:
            return Response({'detail': 'Admin access required.'}, status=status.HTTP_403_FORBIDDEN)
        restaurant.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def _update(self, request, pk, partial):
        restaurant = get_object_or_404(Restaurant, pk=pk)
        if not request.user.is_staff:
            return Response({'detail': 'Admin access required.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = RestaurantSerializer(restaurant, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class FoodItemListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, restaurant_id):
        restaurant = get_object_or_404(Restaurant, pk=restaurant_id)
        foods = restaurant.foods.all() if request.user.is_authenticated and request.user.is_staff else restaurant.foods.filter(is_available=True)
        return Response(FoodItemSerializer(foods, many=True).data)

    def post(self, request, restaurant_id):
        restaurant = get_object_or_404(Restaurant, pk=restaurant_id)
        if not request.user.is_staff:
            return Response({'detail': 'Admin access required.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = FoodItemSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        food = serializer.save(restaurant=restaurant)
        return Response(FoodItemSerializer(food).data, status=status.HTTP_201_CREATED)


class OrderListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        orders = Order.objects.all() if request.user.is_staff else Order.objects.filter(user=request.user)
        orders = orders.select_related('restaurant', 'user').prefetch_related('items')
        return Response(OrderSerializer(orders, many=True).data)

    def post(self, request):
        restaurant = get_object_or_404(Restaurant, pk=request.data.get('restaurant'))
        item_serializer = OrderItemInputSerializer(data=request.data.get('items', []), many=True)
        item_serializer.is_valid(raise_exception=True)

        order = Order.objects.create(
            user=request.user,
            restaurant=restaurant,
            delivery_address=request.data.get('delivery_address', restaurant.address),
            payment_method=request.data.get('payment_method', 'cash'),
            promo_code=str(request.data.get('promo_code', '')).strip().upper(),
        )
        total = Decimal('0.00')

        for item in item_serializer.validated_data:
            food = get_object_or_404(FoodItem, pk=item['food_item_id'], restaurant=restaurant)
            line_total = food.price * item['quantity']
            total += line_total
            OrderItem.objects.create(
                order=order,
                food_item=food,
                quantity=item['quantity'],
                price=food.price,
            )

        discount = Decimal('0.00')
        if order.promo_code:
            promo = get_object_or_404(PromoCode, code=order.promo_code, is_active=True)
            if total < promo.min_order_amount:
                order.delete()
                return Response(
                    {'detail': f'Minimum order amount is {promo.min_order_amount} KZT.'},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            discount = total * Decimal(promo.discount_percent) / Decimal('100')

        order.subtotal_price = total
        order.discount_amount = discount.quantize(Decimal('0.01'))
        order.total_price = max(Decimal('0.00'), total - order.discount_amount)
        order.save(update_fields=['subtotal_price', 'discount_amount', 'total_price'])
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


class OrderDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        filters = {'pk': pk} if request.user.is_staff else {'pk': pk, 'user': request.user}
        order = get_object_or_404(Order.objects.prefetch_related('items'), **filters)
        return Response(OrderSerializer(order).data)

    def delete(self, request, pk):
        filters = {'pk': pk} if request.user.is_staff else {'pk': pk, 'user': request.user}
        order = get_object_or_404(Order, **filters)
        if order.status != 'pending':
            return Response({'detail': 'Only pending orders can be cancelled.'}, status=status.HTTP_400_BAD_REQUEST)
        order.status = 'cancelled'
        order.save(update_fields=['status'])
        return Response(OrderSerializer(order).data)
