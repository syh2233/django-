from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Count, Sum, Avg, Q
from django.http import JsonResponse
from datetime import datetime, timedelta
from django.core.paginator import Paginator
from attractions.models import Attraction, Category
from bookings.models import Booking
from reviews.models import Review
from django.utils import timezone
import json

# 管理员权限检查（从views.py导入）
def is_admin(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def attraction_list(request):
    """景点管理列表"""
    attractions = Attraction.objects.all().order_by('-created_at')

    # 搜索功能
    search_query = request.GET.get('search', '')
    if search_query:
        attractions = attractions.filter(
            name__icontains=search_query
        ) | attractions.filter(
            location__icontains=search_query
        )

    # 分类筛选
    category_id = request.GET.get('category')
    if category_id:
        attractions = attractions.filter(category_id=category_id)

    # 分页
    paginator = Paginator(attractions, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    return render(request, 'admin_dashboard/attraction_list.html', {
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def attraction_create(request):
    """创建景点"""
    if request.method == 'POST':
        # 处理景点创建逻辑
        name = request.POST.get('name')
        slug = request.POST.get('slug')
        description = request.POST.get('description')
        category_id = request.POST.get('category')
        location = request.POST.get('location')
        adult_price = request.POST.get('adult_price')
        child_price = request.POST.get('child_price')
        student_price = request.POST.get('student_price')
        min_price = request.POST.get('min_price')
        max_capacity = request.POST.get('max_capacity')
        opening_hours = request.POST.get('opening_hours')
        is_featured = request.POST.get('is_featured') == 'on'
        is_active = request.POST.get('is_active') == 'on'

        try:
            attraction = Attraction.objects.create(
                name=name,
                slug=slug,
                description=description,
                category_id=category_id,
                location=location,
                adult_price=adult_price,
                child_price=child_price,
                student_price=student_price,
                min_price=min_price,
                max_capacity=max_capacity,
                opening_hours=opening_hours,
                is_featured=is_featured,
                is_active=is_active
            )
            messages.success(request, f'景点 {name} 创建成功！')
            return redirect('admin_dashboard:attraction_list')
        except Exception as e:
            messages.error(request, f'创建失败：{str(e)}')

    categories = Category.objects.all()
    return render(request, 'admin_dashboard/attraction_form.html', {
        'categories': categories,
        'action': 'create',
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def attraction_detail(request, pk):
    """景点详情"""
    attraction = get_object_or_404(Attraction, pk=pk)

    # 获取预约和评价统计
    booking_count = Booking.objects.filter(attraction=attraction).count()
    review_count = Review.objects.filter(attraction=attraction).count()

    # 最近预约
    recent_bookings = Booking.objects.filter(
        attraction=attraction
    ).select_related('user').order_by('-created_at')[:10]

    # 评价
    reviews = Review.objects.filter(
        attraction=attraction
    ).select_related('user').order_by('-created_at')

    return render(request, 'admin_dashboard/attraction_detail.html', {
        'attraction': attraction,
        'booking_count': booking_count,
        'review_count': review_count,
        'recent_bookings': recent_bookings,
        'reviews': reviews,
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def attraction_edit(request, pk):
    """编辑景点"""
    attraction = get_object_or_404(Attraction, pk=pk)

    if request.method == 'POST':
        # 处理景点编辑逻辑
        attraction.name = request.POST.get('name')
        attraction.slug = request.POST.get('slug')
        attraction.description = request.POST.get('description')
        attraction.category_id = request.POST.get('category')
        attraction.location = request.POST.get('location')
        attraction.adult_price = request.POST.get('adult_price')
        attraction.child_price = request.POST.get('child_price')
        attraction.student_price = request.POST.get('student_price')
        attraction.min_price = request.POST.get('min_price')
        attraction.max_capacity = request.POST.get('max_capacity')
        attraction.opening_hours = request.POST.get('opening_hours')
        attraction.is_featured = request.POST.get('is_featured') == 'on'
        attraction.is_active = request.POST.get('is_active') == 'on'

        try:
            attraction.save()
            messages.success(request, f'景点 {attraction.name} 更新成功！')
            return redirect('admin_dashboard:attraction_detail', pk=pk)
        except Exception as e:
            messages.error(request, f'更新失败：{str(e)}')

    categories = Category.objects.all()
    return render(request, 'admin_dashboard/attraction_form.html', {
        'attraction': attraction,
        'categories': categories,
        'action': 'edit',
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def attraction_activate(request, pk):
    """启用景点"""
    attraction = get_object_or_404(Attraction, pk=pk)

    attraction.is_active = True
    attraction.save()

    messages.success(request, f'景点 {attraction.name} 已启用！')
    return redirect('admin_dashboard:attraction_list')

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def attraction_deactivate(request, pk):
    """禁用景点"""
    attraction = get_object_or_404(Attraction, pk=pk)

    attraction.is_active = False
    attraction.save()

    messages.warning(request, f'景点 {attraction.name} 已禁用！')
    return redirect('admin_dashboard:attraction_list')

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def attraction_delete(request, pk):
    """删除景点"""
    attraction = get_object_or_404(Attraction, pk=pk)

    if request.method == 'POST':
        attraction.delete()
        messages.success(request, f'景点 {attraction.name} 已删除！')
        return redirect('admin_dashboard:attraction_list')

    return render(request, 'admin_dashboard/attraction_delete.html', {'attraction': attraction})

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def booking_list(request):
    """预约管理列表"""
    bookings = Booking.objects.all().select_related('user', 'attraction').order_by('-created_at')

    # 状态筛选
    status_filter = request.GET.get('status')
    if status_filter:
        bookings = bookings.filter(status=status_filter)

    # 日期筛选
    date_filter = request.GET.get('date')
    if date_filter:
        try:
            filter_date = datetime.strptime(date_filter, '%Y-%m-%d').date()
            bookings = bookings.filter(visit_date=filter_date)
        except ValueError:
            pass

    # 分页
    paginator = Paginator(bookings, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'admin_dashboard/booking_list.html', {
        'page_obj': page_obj,
        'status_filter': status_filter,
        'date_filter': date_filter,
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def booking_detail(request, pk):
    """预约详情"""
    booking = get_object_or_404(Booking, pk=pk)

    return render(request, 'admin_dashboard/booking_detail.html', {
        'booking': booking,
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def booking_confirm(request, pk):
    """确认预约"""
    booking = get_object_or_404(Booking, pk=pk)

    if booking.status == 'pending':
        booking.status = 'confirmed'
        if not booking.confirmed_at:
            booking.confirmed_at = timezone.now()
        booking.save()
        messages.success(request, f'预约 #{booking.id} 已确认！')

    return redirect('admin_dashboard:booking_detail', pk=pk)

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def booking_cancel(request, pk):
    """取消预约"""
    booking = get_object_or_404(Booking, pk=pk)

    if booking.status == 'pending' or booking.status == 'confirmed':
        booking.status = 'cancelled'
        if getattr(booking, 'payment_status', None) == 'paid':
            booking.payment_status = 'refunded'
            booking.refunded_at = timezone.now()
        booking.save()
        messages.success(request, f'预约 #{booking.id} 已取消！')

    return redirect('admin_dashboard:booking_detail', pk=pk)

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def review_list(request):
    """评价管理列表"""
    reviews = Review.objects.all().select_related('user', 'attraction').order_by('-created_at')

    # 审核状态筛选
    status_filter = request.GET.get('approved')
    if status_filter == 'true':
        reviews = reviews.filter(is_approved=True)
    elif status_filter == 'false':
        reviews = reviews.filter(is_approved=False)

    # 分页
    paginator = Paginator(reviews, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'admin_dashboard/review_list.html', {
        'page_obj': page_obj,
        'status_filter': status_filter,
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def review_detail(request, pk):
    """评价详情"""
    review = get_object_or_404(Review, pk=pk)

    return render(request, 'admin_dashboard/review_detail.html', {
        'review': review,
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def review_approve(request, pk):
    """通过评价"""
    review = get_object_or_404(Review, pk=pk)

    review.is_approved = True
    review.save()
    messages.success(request, '评价已通过审核！')

    return redirect('admin_dashboard:review_detail', pk=pk)

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def review_reject(request, pk):
    """拒绝评价"""
    review = get_object_or_404(Review, pk=pk)

    review.is_approved = False
    review.save()
    messages.success(request, '评价已被拒绝！')

    return redirect('admin_dashboard:review_detail', pk=pk)

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def review_delete(request, pk):
    """删除评价"""
    review = get_object_or_404(Review, pk=pk)

    if request.method == 'POST':
        review.delete()
        messages.success(request, '评价已删除！')
        return redirect('admin_dashboard:review_list')

    return render(request, 'admin_dashboard/review_delete.html', {'review': review})

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def statistics(request):
    """数据统计总览"""

    # 用户统计
    current_time = timezone.now()
    user_stats = User.objects.filter(is_active=True).aggregate(
        total=Count('id'),
        this_month=Count('id', filter=Q(date_joined__month=current_time.month)),
        this_year=Count('id', filter=Q(date_joined__year=current_time.year))
    )

    # 预约统计
    booking_stats = Booking.objects.aggregate(
        total=Count('id'),
        pending=Count('id', filter=Q(status='pending')),
        confirmed=Count('id', filter=Q(status='confirmed')),
        completed=Count('id', filter=Q(status='completed')),
        cancelled=Count('id', filter=Q(status='cancelled')),
        total_revenue=Sum('total_price', filter=Q(payment_status='paid'))
    )

    # 评价统计
    review_stats = Review.objects.aggregate(
        total=Count('id'),
        approved=Count('id', filter=Q(is_approved=True)),
        pending=Count('id', filter=Q(is_approved=False)),
        avg_rating=Avg('rating')
    )

    # 景点统计
    attraction_stats = Attraction.objects.filter(is_active=True).aggregate(
        total=Count('id'),
        featured=Count('id', filter=Q(is_featured=True))
    )

    context = {
        'user_stats': user_stats,
        'booking_stats': booking_stats,
        'review_stats': review_stats,
        'attraction_stats': attraction_stats,
    }

    return render(request, 'admin_dashboard/statistics.html', context)

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def user_statistics(request):
    """用户统计详情"""

    # 用户注册趋势（最近30天）
    thirty_days_ago = timezone.now().date() - timedelta(days=30)
    user_trend = User.objects.filter(
        date_joined__date__gte=thirty_days_ago
    ).values('date_joined__date').annotate(count=Count('id')).order_by('date_joined__date')

    return render(request, 'admin_dashboard/user_statistics.html', {
        'user_trend': user_trend,
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def booking_statistics(request):
    """预约统计详情"""

    # 预约状态分布
    booking_status = Booking.objects.values('status').annotate(count=Count('id'))

    # 最近30天预约趋势
    thirty_days_ago = timezone.now().date() - timedelta(days=30)
    booking_trend = Booking.objects.filter(
        created_at__date__gte=thirty_days_ago
    ).values('created_at__date').annotate(count=Count('id')).order_by('created_at__date')

    return render(request, 'admin_dashboard/booking_statistics.html', {
        'booking_status': booking_status,
        'booking_trend': booking_trend,
    })

@login_required(login_url='admin_dashboard:login')
@user_passes_test(is_admin, login_url='admin_dashboard:login')
def revenue_statistics(request):
    """收入统计详情"""

    total_revenue = Booking.objects.filter(payment_status='paid').aggregate(total=Sum('total_price'))['total'] or 0

    # 收入统计（按月份）
    monthly_revenue = Booking.objects.filter(
        payment_status='paid'
    ).values('paid_at__month').annotate(
        revenue=Sum('total_price')
    ).order_by('paid_at__month')

    # 热门景点收入
    top_revenue_attractions = Attraction.objects.annotate(
        revenue=Sum('booking__total_price', filter=Q(booking__payment_status='paid'))
    ).order_by('-revenue')[:10]

    return render(request, 'admin_dashboard/revenue_statistics.html', {
        'monthly_revenue': monthly_revenue,
        'top_revenue_attractions': top_revenue_attractions,
        'total_revenue': total_revenue,
    })
