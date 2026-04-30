from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

from .models import User, CustomerProfile


def register_view(request):

    # إذا المستخدم مسجل دخول
    if request.user.is_authenticated:
        return redirect('accounts:login')

    # عند إرسال الفورم
    if request.method == 'POST':

        full_name = request.POST.get('full_name', '').strip()

        username = request.POST.get('username', '').strip()

        email = request.POST.get('email', '').strip()

        phone_number = request.POST.get('phone_number', '').strip()

        password = request.POST.get('password', '').strip()

        confirm_password = request.POST.get(
            'confirm_password',
            ''
        ).strip()

        # التحقق من الحقول
        if not username or not password:
            messages.error(
                request,
                'اسم المستخدم وكلمة المرور مطلوبان'
            )

            return render(
                request,
                'accounts-templates/register.html'
            )

        # التحقق من تطابق كلمة المرور
        if password != confirm_password:

            messages.error(
                request,
                'كلمتا المرور غير متطابقتين'
            )

            return render(
                request,
                'accounts-templates/register.html'
            )

        # التحقق من اسم المستخدم
        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                'اسم المستخدم مستخدم بالفعل'
            )

            return render(
                request,
                'accounts-templates/register.html'
            )

        # إنشاء المستخدم
        user = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            phone_number=phone_number
        )

        # إنشاء ملف العميل
        CustomerProfile.objects.create(
            user=user,
            full_name=full_name
        )

        messages.success(
            request,
            'تم إنشاء الحساب بنجاح'
        )

        return redirect('accounts:login')

    return render(
        request,
        'accounts-templates/register.html'
    )


def login_view(request):

    # إذا المستخدم مسجل دخول
    if request.user.is_authenticated:
        return redirect('/')

    # عند إرسال الفورم
    if request.method == 'POST':

        username = request.POST.get(
            'username',
            ''
        ).strip()

        password = request.POST.get(
            'password',
            ''
        ).strip()

        # التحقق من المستخدم
        user = authenticate(
            request,
            username=username,
            password=password
        )

        # إذا البيانات صحيحة
        if user is not None:

            login(request, user)

            messages.success(
                request,
                'تم تسجيل الدخول بنجاح'
            )

            return redirect('/')

        else:

            messages.error(
                request,
                'اسم المستخدم أو كلمة المرور غير صحيحة'
            )

    return render(
        request,
        'accounts-templates/login.html'
    )