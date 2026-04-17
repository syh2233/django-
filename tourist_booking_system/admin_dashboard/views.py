from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from attractions.models import Attraction
from bookings.models import Booking
from reviews.models import Review


def is_admin(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)


def admin_login(request):
    """管理员登录"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None and is_admin(user):
            login(request, user)
            messages.success(request, '管理员登录成功。')
            return redirect('admin_dashboard:dashboard')

        messages.error(request, '用户名或密码错误，或权限不足。')

    return render(request, 'admin_dashboard/login.html')


def admin_logout(request):
    """管理员退出"""
    logout(request)
    messages.success(request, '已安全退出。')
    return redirect('admin_dashboard:login')


@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def dashboard(request):
    """管理后台首页"""
    total_users = User.objects.filter(is_active=True).count()
    total_attractions = Attraction.objects.filter(is_active=True).count()
    total_bookings = Booking.objects.count()
    total_reviews = Review.objects.count()

    today = timezone.now().date()
    today_bookings = Booking.objects.filter(created_at__date=today).count()
    today_users = User.objects.filter(date_joined__date=today).count()

    pending_bookings = Booking.objects.filter(status='pending').count()
    pending_reviews = Review.objects.filter(is_approved=False).count()

    seven_days_ago = today - timedelta(days=7)
    recent_bookings = (
        Booking.objects.filter(created_at__date__gte=seven_days_ago)
        .values('created_at__date')
        .annotate(count=Count('id'))
        .order_by('created_at__date')
    )

    popular_attractions = Attraction.objects.hot()[:5]
    latest_reviews = (
        Review.objects.filter(is_approved=True)
        .select_related('user', 'attraction')
        .order_by('-created_at')[:5]
    )

    context = {
        'total_users': total_users,
        'total_attractions': total_attractions,
        'total_bookings': total_bookings,
        'total_reviews': total_reviews,
        'today_bookings': today_bookings,
        'today_users': today_users,
        'pending_bookings': pending_bookings,
        'pending_reviews': pending_reviews,
        'recent_bookings': recent_bookings,
        'popular_attractions': popular_attractions,
        'latest_reviews': latest_reviews,
    }
    return render(request, 'admin_dashboard/dashboard.html', context)


@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def user_list(request):
    """用户管理列表"""
    users = User.objects.all().order_by('-date_joined')

    search_query = request.GET.get('search', '')
    if search_query:
        users = users.filter(username__icontains=search_query) | users.filter(
            email__icontains=search_query
        )

    paginator = Paginator(users, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'admin_dashboard/user_list.html',
        {
            'page_obj': page_obj,
            'search_query': search_query,
        },
    )


@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def user_detail(request, pk):
    """用户详情"""
    user = get_object_or_404(User, pk=pk)
    bookings = Booking.objects.filter(user=user).order_by('-created_at')
    reviews = Review.objects.filter(user=user).order_by('-created_at')

    return render(
        request,
        'admin_dashboard/user_detail.html',
        {
            'user': user,
            'bookings': bookings,
            'reviews': reviews,
        },
    )


@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def user_delete(request, pk):
    """删除用户"""
    user = get_object_or_404(User, pk=pk)

    if user.pk == request.user.pk:
        messages.error(request, '当前登录管理员不能删除自己。')
        return redirect('admin_dashboard:user_detail', pk=user.pk)

    if request.method == 'POST':
        username = user.username
        user.delete()
        messages.success(request, f'用户 {username} 已删除。')
        return redirect('admin_dashboard:user_list')

    bookings = Booking.objects.filter(user=user)
    reviews = Review.objects.filter(user=user)
    return render(
        request,
        'admin_dashboard/user_delete.html',
        {
            'user': user,
            'bookings': bookings,
            'reviews': reviews,
        },
    )
