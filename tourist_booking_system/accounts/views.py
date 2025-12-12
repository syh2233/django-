from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm, UserProfileForm
from .models import UserProfile

def register(request):
    """用户注册"""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, '注册成功！请登录。')
            return redirect('accounts:login')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

def user_login(request):
    """用户登录"""
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, '登录成功！')
                return redirect('attractions:list')
            else:
                messages.error(request, '用户名或密码错误！')
    else:
        form = UserLoginForm()
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def profile(request):
    """个人资料"""
    # 获取或创建用户资料
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)

    # 获取统计数据
    from bookings.models import Booking
    from reviews.models import Review

    # 预约统计
    total_bookings = Booking.objects.filter(user=request.user).count()
    completed_bookings = Booking.objects.filter(user=request.user, status='confirmed').count()

    # 评价统计
    total_reviews = Review.objects.filter(user=request.user).count()

    # 获取最近的预约和评价
    recent_bookings = Booking.objects.filter(user=request.user).order_by('-created_at')[:3]
    recent_reviews = Review.objects.filter(user=request.user).order_by('-created_at')[:3]

    return render(request, 'accounts/profile.html', {
        'user_profile': user_profile,
        'total_bookings': total_bookings,
        'completed_bookings': completed_bookings,
        'total_reviews': total_reviews,
        'recent_bookings': recent_bookings,
        'recent_reviews': recent_reviews,
    })

@login_required
def edit_profile(request):
    """编辑个人资料"""
    # 获取或创建用户资料
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=user_profile)
        if form.is_valid():
            form.save()
            messages.success(request, '个人资料更新成功！')
            return redirect('accounts:profile')
    else:
        form = UserProfileForm(instance=user_profile)
    return render(request, 'accounts/edit_profile.html', {'form': form})

def user_logout(request):
    """用户登出"""
    logout(request)
    messages.success(request, '您已成功登出！')
    return redirect('attractions:list')
