from django.contrib import admin
from .models import User, Category, Dish, Cart, Order, OrderItem


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'nickname', 'openid', 'phone', 'created_at']
    search_fields = ['nickname', 'openid', 'phone']
    list_filter = ['created_at']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'sort']
    list_editable = ['name', 'sort']
    search_fields = ['name']


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = ['dish', 'quantity', 'price']
    readonly_fields = ['dish', 'quantity', 'price']


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'category', 'price', 'is_hot', 'is_on_sale', 'created_at']
    list_editable = ['price', 'is_hot', 'is_on_sale']
    list_filter = ['category', 'is_hot', 'is_on_sale', 'created_at']
    search_fields = ['name', 'description']
    list_per_page = 20


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'dish', 'quantity', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__nickname', 'dish__name']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'order_no', 'user', 'total_amount', 'status', 'created_at', 'updated_at']
    list_editable = ['status']
    list_filter = ['status', 'created_at']
    search_fields = ['order_no', 'user__nickname']
    inlines = [OrderItemInline]
    actions = ['make_completed', 'make_cancelled']

    def make_completed(self, request, queryset):
        queryset.update(status=4)
    make_completed.short_description = '标记为已完成'

    def make_cancelled(self, request, queryset):
        queryset.update(status=5)
    make_cancelled.short_description = '标记为已取消'
