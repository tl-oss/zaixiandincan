from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.db import transaction
from .models import User, Category, Dish, Cart, Order, OrderItem
from .serializers import UserSerializer, CategorySerializer, DishSerializer, CartSerializer, OrderSerializer


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=False, methods=['post'])
    def login(self, request):
        openid = request.data.get('openid')
        nickname = request.data.get('nickname', '')
        avatar = request.data.get('avatar', '')

        if not openid:
            return Response({'error': 'openid不能为空'}, status=status.HTTP_400_BAD_REQUEST)

        user, created = User.objects.get_or_create(
            openid=openid,
            defaults={'nickname': nickname, 'avatar': avatar}
        )

        if not created and (nickname or avatar):
            if nickname:
                user.nickname = nickname
            if avatar:
                user.avatar = avatar
            user.save()

        serializer = self.get_serializer(user)
        return Response(serializer.data)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    @action(detail=False, methods=['get'])
    def list_with_dishes(self, request):
        categories = Category.objects.all()
        result = []
        for category in categories:
            cat_data = CategorySerializer(category).data
            dishes = Dish.objects.filter(category=category, is_on_sale=True)
            cat_data['dishes'] = DishSerializer(dishes, many=True, context={'request': request}).data
            result.append(cat_data)
        return Response(result)


class DishViewSet(viewsets.ModelViewSet):
    queryset = Dish.objects.all()
    serializer_class = DishSerializer
    parser_classes = (MultiPartParser, FormParser)

    def get_queryset(self):
        queryset = Dish.objects.all()
        category_id = self.request.query_params.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        on_sale = self.request.query_params.get('on_sale')
        if on_sale:
            queryset = queryset.filter(is_on_sale=True)
        hot = self.request.query_params.get('hot')
        if hot:
            queryset = queryset.filter(is_hot=True)
        return queryset


class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer

    def get_queryset(self):
        queryset = Cart.objects.all()
        user_id = self.request.query_params.get('user_id')
        if user_id:
            queryset = queryset.filter(user_id=user_id)
        return queryset

    @action(detail=False, methods=['post'])
    def update_quantity(self, request):
        cart_id = request.data.get('cart_id')
        quantity = request.data.get('quantity', 1)

        try:
            cart = Cart.objects.get(id=cart_id)
            if quantity <= 0:
                cart.delete()
                return Response({'message': '已移除'})
            cart.quantity = quantity
            cart.save()
            return Response(CartSerializer(cart).data)
        except Cart.DoesNotExist:
            return Response({'error': '购物车项不存在'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['post'])
    def clear(self, request):
        user_id = request.data.get('user_id')
        if user_id:
            Cart.objects.filter(user_id=user_id).delete()
        return Response({'message': '购物车已清空'})


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    def get_queryset(self):
        queryset = Order.objects.all()
        user_id = self.request.query_params.get('user_id')
        if user_id:
            queryset = queryset.filter(user_id=user_id)
        status = self.request.query_params.get('status')
        if status is not None:
            queryset = queryset.filter(status=status)
        return queryset

    @action(detail=False, methods=['post'])
    @transaction.atomic
    def create_order(self, request):
        user_id = request.data.get('user_id')
        remark = request.data.get('remark', '')

        if not user_id:
            return Response({'error': '用户ID不能为空'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({'error': '用户不存在'}, status=status.HTTP_404_NOT_FOUND)

        cart_items = Cart.objects.filter(user=user)
        if not cart_items.exists():
            return Response({'error': '购物车为空'}, status=status.HTTP_400_BAD_REQUEST)

        total_amount = sum(item.dish.price * item.quantity for item in cart_items)

        order = Order.objects.create(
            user=user,
            total_amount=total_amount,
            status=1,
            remark=remark
        )

        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                dish=cart_item.dish,
                quantity=cart_item.quantity,
                price=cart_item.dish.price
            )

        cart_items.delete()

        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        order = self.get_object()
        new_status = request.data.get('status')
        if new_status is not None and 0 <= new_status <= 5:
            order.status = new_status
            order.save()
            return Response(OrderSerializer(order).data)
        return Response({'error': '无效的状态值'}, status=status.HTTP_400_BAD_REQUEST)
