from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, CustomerProfile, Address


admin.site.site_header = 'لوحة تحكم متجر فهمني'
admin.site.site_title = 'إدارة متجر فهمني'
admin.site.index_title = 'إدارة المتجر'


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'email',
        'phone_number',
        'is_staff',
        'is_active',
    )

    search_fields = (
        'username',
        'email',
        'phone_number',
    )

    list_filter = (
        'is_staff',
        'is_active',
        'is_superuser',
    )

    fieldsets = (
        ('بيانات تسجيل الدخول', {
            'fields': ('username', 'password')
        }),
        ('المعلومات الشخصية', {
            'fields': ('first_name', 'last_name', 'email', 'phone_number')
        }),
        ('الصلاحيات', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('تواريخ مهمة', {
            'fields': ('last_login', 'date_joined')
        }),
    )

    add_fieldsets = (
        ('إنشاء مستخدم جديد', {
            'classes': ('wide',),
            'fields': (
                'username',
                'email',
                'phone_number',
                'password1',
                'password2',
                'is_staff',
                'is_active',
            ),
        }),
    )


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'user',
        'created_at',
    )

    search_fields = (
        'full_name',
        'user__username',
        'user__email',
    )

    readonly_fields = (
        'created_at',
    )


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = (
        'customer',
        'city',
        'district',
        'street',
        'building_number',
        'is_default',
    )

    search_fields = (
        'customer__full_name',
        'city',
        'district',
        'street',
    )

    list_filter = (
        'city',
        'is_default',
    )