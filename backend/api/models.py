from django.db import models
import uuid


class User(models.Model):
    openid = models.CharField(max_length=100, unique=True, verbose_name='微信OpenID')
    nickname = models.CharField(max_length=100, blank=True, verbose_name='昵称')
    avatar = models.CharField(max_length=500, blank=True, verbose_name='头像')
    phone = models.CharField(max_length=20, blank=True, verbose_name='手机号')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.nickname or self.openid


class Category(models.Model):
    name = models.CharField(max_length=50, verbose_name='分类名称')
    icon = models.CharField(max_length=200, blank=True, verbose_name='图标')
    sort = models.IntegerField(default=0, verbose_name='排序')

    class Meta:
        verbose_name = '菜品分类'
        verbose_name_plural = verbose_name
        ordering = ['sort', 'id']

    def __str__(self):
        return self.name


class Dish(models.Model):
    name = models.CharField(max_length=100, verbose_name='菜品名称')
    description = models.TextField(blank=True, verbose_name='菜品描述')
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name='价格')
    image = models.ImageField(upload_to='dishes/', verbose_name='菜品图片')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='dishes', verbose_name='分类')
    is_hot = models.BooleanField(default=False, verbose_name='是否热销')
    is_on_sale = models.BooleanField(default=True, verbose_name='是否上架')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '菜品'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='carts', verbose_name='用户')
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, verbose_name='菜品')
    quantity = models.IntegerField(default=1, verbose_name='数量')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '购物车'
        verbose_name_plural = verbose_name
        unique_together = ('user', 'dish')

    def __str__(self):
        return f'{self.user.nickname} - {self.dish.name}'


class Order(models.Model):
    STATUS_CHOICES = (
        (0, '待付款'),
        (1, '待接单'),
        (2, '制作中'),
        (3, '待取餐'),
        (4, '已完成'),
        (5, '已取消'),
    )

    order_no = models.CharField(max_length=50, unique=True, verbose_name='订单号')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name='用户')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='总金额')
    status = models.IntegerField(choices=STATUS_CHOICES, default=0, verbose_name='订单状态')
    remark = models.TextField(blank=True, verbose_name='备注')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '订单'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.order_no

    def save(self, *args, **kwargs):
        if not self.order_no:
            self.order_no = 'ORD' + uuid.uuid4().hex[:16].upper()
        super().save(*args, **kwargs)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='订单')
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, verbose_name='菜品')
    quantity = models.IntegerField(verbose_name='数量')
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name='单价')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '订单项'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.order.order_no} - {self.dish.name}'
