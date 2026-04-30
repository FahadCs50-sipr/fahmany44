from django.contrib import admin
from .models import Category, Product, ProductImage, Stock


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    verbose_name = 'صورة منتج'
    verbose_name_plural = 'صور المنتج'


class StockInline(admin.StackedInline):
    model = Stock
    extra = 0
    max_num = 1
    verbose_name = 'المخزون'
    verbose_name_plural = 'المخزون'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'slug',
        'is_active',
    )

    search_fields = (
        'name',
        'slug',
    )

    list_filter = (
        'is_active',
    )

    prepopulated_fields = {
        'slug': ('name',)
    }


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'price',
        'discount_price',
        'final_price',
        'is_active',
        'created_at',
    )

    search_fields = (
        'name',
        'description',
    )

    list_filter = (
        'category',
        'is_active',
        'created_at',
    )

    prepopulated_fields = {
        'slug': ('name',)
    }

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    inlines = [
        ProductImageInline,
        StockInline,
    ]


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = (
        'product',
        'is_main',
        'alt_text',
    )

    search_fields = (
        'product__name',
        'alt_text',
    )

    list_filter = (
        'is_main',
    )


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = (
        'product',
        'quantity',
    )

    search_fields = (
        'product__name',
    )