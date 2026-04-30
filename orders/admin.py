from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem, Payment, Shipment


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 1
    verbose_name = 'عنصر في السلة'
    verbose_name_plural = 'عناصر السلة'


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'total_price',
        'created_at',
        'updated_at',
    )

    search_fields = (
        'user__username',
        'user__email',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    inlines = [
        CartItemInline,
    ]


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = (
        'cart',
        'product',
        'quantity',
        'total_price',
    )

    search_fields = (
        'cart__user__username',
        'product__name',
    )


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = (
        'total_price',
    )
    verbose_name = 'عنصر طلب'
    verbose_name_plural = 'عناصر الطلب'


class PaymentInline(admin.StackedInline):
    model = Payment
    extra = 0
    max_num = 1
    verbose_name = 'الدفع'
    verbose_name_plural = 'الدفع'


class ShipmentInline(admin.StackedInline):
    model = Shipment
    extra = 0
    max_num = 1
    verbose_name = 'الشحن'
    verbose_name_plural = 'الشحن'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'status',
        'total_amount',
        'shipping_city',
        'created_at',
    )

    search_fields = (
        'id',
        'user__username',
        'user__email',
        'shipping_city',
        'shipping_address',
    )

    list_filter = (
        'status',
        'shipping_city',
        'created_at',
    )

    readonly_fields = (
        'created_at',
    )

    inlines = [
        OrderItemInline,
        PaymentInline,
        ShipmentInline,
    ]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = (
        'order',
        'product_name',
        'price',
        'quantity',
        'total_price',
    )

    search_fields = (
        'order__id',
        'product_name',
    )


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'order',
        'method',
        'status',
        'transaction_id',
        'paid_at',
    )

    search_fields = (
        'order__id',
        'transaction_id',
        'method',
    )

    list_filter = (
        'status',
        'method',
        'paid_at',
    )


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        'order',
        'company_name',
        'tracking_number',
        'shipped_at',
        'delivered_at',
    )

    search_fields = (
        'order__id',
        'company_name',
        'tracking_number',
    )