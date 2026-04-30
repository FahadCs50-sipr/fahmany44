from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(
        blank=True,
        verbose_name='البريد الإلكتروني'
    )
    first_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name='الاسم الأول'
    )
    last_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name='اسم العائلة'
    )
    phone_number = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='رقم الجوال'
    )

    class Meta:
        verbose_name = 'مستخدم'
        verbose_name_plural = 'المستخدمون'

    def __str__(self):
        return self.username


class CustomerProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='customer_profile',
        verbose_name='المستخدم'
    )
    full_name = models.CharField(
        max_length=150,
        verbose_name='الاسم الكامل'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاريخ إنشاء ملف العميل'
    )

    class Meta:
        verbose_name = 'ملف عميل'
        verbose_name_plural = 'ملفات العملاء'

    def __str__(self):
        return self.full_name


class Address(models.Model):
    customer = models.ForeignKey(
        CustomerProfile,
        on_delete=models.CASCADE,
        related_name='addresses',
        verbose_name='العميل'
    )
    city = models.CharField(
        max_length=100,
        default='الرياض',
        verbose_name='المدينة'
    )
    district = models.CharField(
        max_length=100,
        verbose_name='الحي'
    )
    street = models.CharField(
        max_length=150,
        verbose_name='الشارع'
    )
    building_number = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='رقم المبنى'
    )
    is_default = models.BooleanField(
        default=False,
        verbose_name='العنوان الافتراضي'
    )

    class Meta:
        verbose_name = 'عنوان'
        verbose_name_plural = 'العناوين'

    def __str__(self):
        return f'{self.city} - {self.district}'