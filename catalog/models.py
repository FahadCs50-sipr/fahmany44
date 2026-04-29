from django.db import models


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='اسم التصنيف'
    )
    slug = models.SlugField(
        max_length=120,
        unique=True,
        verbose_name='الرابط المختصر'
    )
    description = models.TextField(
        blank=True,
        verbose_name='الوصف'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='نشط'
    )

    class Meta:
        verbose_name = 'تصنيف'
        verbose_name_plural = 'التصنيفات'

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name='التصنيف'
    )
    name = models.CharField(
        max_length=150,
        verbose_name='اسم المنتج'
    )
    slug = models.SlugField(
        max_length=180,
        unique=True,
        verbose_name='الرابط المختصر'
    )
    description = models.TextField(
        verbose_name='وصف المنتج'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='السعر'
    )
    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='سعر الخصم'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='متاح للبيع'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاريخ الإضافة'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='آخر تحديث'
    )

    class Meta:
        verbose_name = 'منتج'
        verbose_name_plural = 'المنتجات'

    def __str__(self):
        return self.name

    @property
    def final_price(self):
        return self.discount_price if self.discount_price else self.price


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name='المنتج'
    )
    image = models.ImageField(
        upload_to='products/',
        verbose_name='الصورة'
    )
    alt_text = models.CharField(
        max_length=150,
        blank=True,
        verbose_name='النص البديل'
    )
    is_main = models.BooleanField(
        default=False,
        verbose_name='الصورة الرئيسية'
    )

    class Meta:
        verbose_name = 'صورة منتج'
        verbose_name_plural = 'صور المنتجات'

    def __str__(self):
        return self.product.name


class Stock(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='stock',
        verbose_name='المنتج'
    )
    quantity = models.PositiveIntegerField(
        default=0,
        verbose_name='الكمية'
    )

    class Meta:
        verbose_name = 'مخزون'
        verbose_name_plural = 'المخزون'

    def __str__(self):
        return f'{self.product.name} - {self.quantity}'