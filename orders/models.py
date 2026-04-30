from decimal import Decimal
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from catalog.models import Product


class Cart(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='cart',
        verbose_name='المستخدم'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاريخ إنشاء السلة'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='آخر تحديث للسلة'
    )

    class Meta:
        verbose_name = 'سلة'
        verbose_name_plural = 'السلات'

    def __str__(self):
        return f'سلة المستخدم: {self.user}'

    @property
    def total_price(self):
        return sum(item.total_price for item in self.items.all())


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='السلة'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='cart_items',
        verbose_name='المنتج'
    )
    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name='الكمية'
    )

    class Meta:
        verbose_name = 'عنصر سلة'
        verbose_name_plural = 'عناصر السلة'
        unique_together = ('cart', 'product')

    def __str__(self):
        return f'{self.product.name} × {self.quantity}'

    @property
    def total_price(self):
        return self.product.final_price * self.quantity


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'قيد الانتظار'
        PAID = 'paid', 'مدفوع'
        SHIPPED = 'shipped', 'تم الشحن'
        DELIVERED = 'delivered', 'تم التسليم'
        CANCELLED = 'cancelled', 'ملغي'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='orders',
        verbose_name='المستخدم'
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name='حالة الطلب'
    )
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))],
        verbose_name='إجمالي الطلب'
    )
    shipping_city = models.CharField(
        max_length=100,
        default='الرياض',
        verbose_name='مدينة الشحن'
    )
    shipping_address = models.TextField(
        verbose_name='عنوان الشحن'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاريخ إنشاء الطلب'
    )

    class Meta:
        verbose_name = 'طلب'
        verbose_name_plural = 'الطلبات'
        ordering = ['-created_at']

    def __str__(self):
        return f'طلب رقم {self.id}'


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='الطلب'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='order_items',
        verbose_name='المنتج'
    )
    product_name = models.CharField(
        max_length=150,
        verbose_name='اسم المنتج وقت الطلب'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        verbose_name='السعر وقت الطلب'
    )
    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name='الكمية'
    )

    class Meta:
        verbose_name = 'عنصر طلب'
        verbose_name_plural = 'عناصر الطلب'

    def __str__(self):
        return f'{self.product_name} × {self.quantity}'

    @property
    def total_price(self):
        return self.price * self.quantity


class Payment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'قيد الانتظار'
        SUCCESS = 'success', 'ناجح'
        FAILED = 'failed', 'فشل'
        REFUNDED = 'refunded', 'مسترجع'

    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name='payment',
        verbose_name='الطلب'
    )
    method = models.CharField(
        max_length=50,
        verbose_name='طريقة الدفع'
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name='حالة الدفع'
    )
    transaction_id = models.CharField(
        max_length=150,
        blank=True,
        verbose_name='رقم عملية الدفع'
    )
    paid_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='وقت الدفع'
    )

    class Meta:
        verbose_name = 'دفعة'
        verbose_name_plural = 'المدفوعات'

    def __str__(self):
        return f'دفع الطلب رقم {self.order.id}'


class Shipment(models.Model):
    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name='shipment',
        verbose_name='الطلب'
    )
    company_name = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='شركة الشحن'
    )
    tracking_number = models.CharField(
        max_length=150,
        blank=True,
        verbose_name='رقم التتبع'
    )
    shipped_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='وقت الشحن'
    )
    delivered_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='وقت التسليم'
    )

    class Meta:
        verbose_name = 'شحنة'
        verbose_name_plural = 'الشحنات'

    def __str__(self):
        return f'شحنة الطلب رقم {self.order.id}'