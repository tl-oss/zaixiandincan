from rest_framework import serializers
from .models import User, Category, Dish, Cart, Order, OrderItem


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'openid', 'nickname', 'avatar', 'phone', 'created_at']


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'icon', 'sort']


class DishSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    image = serializers.SerializerMethodField()

    class Meta:
        model = Dish
        fields = ['id', 'name', 'description', 'price', 'image', 'category', 'category_name', 'is_hot', 'is_on_sale', 'created_at']

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        elif obj.image:
            return '/media/' + str(obj.image)
        return None


class CartSerializer(serializers.ModelSerializer):
    dish = DishSerializer(read_only=True)
    dish_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'dish', 'dish_id', 'quantity', 'created_at']

    def create(self, validated_data):
        user_id = self.context['request'].data.get('user_id')
        user = User.objects.get(id=user_id)
        dish_id = validated_data.pop('dish_id')
        dish = Dish.objects.get(id=dish_id)
        quantity = validated_data.get('quantity', 1)

        cart, created = Cart.objects.get_or_create(
            user=user,
            dish=dish,
            defaults={'quantity': quantity}
        )

        if not created:
            cart.quantity += quantity
            cart.save()

        return cart


class OrderItemSerializer(serializers.ModelSerializer):
    dish = DishSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'dish', 'quantity', 'price', 'created_at']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    status_text = serializers.CharField(source='get_status_display', read_only=True)
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'order_no', 'total_amount', 'status', 'status_text', 'remark', 'created_at', 'items']
        read_only_fields = ['order_no', 'status']
