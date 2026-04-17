from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError, transaction
from django.http import JsonResponse
from django.utils import timezone
from django.utils.dateparse import parse_date
from .models import Booking
from .emailing import send_booking_confirmation_email

@login_required
def booking_list(request):
    """预约列表"""
    bookings = (
        Booking.objects
        .filter(user=request.user)
        .select_related('attraction')
        .order_by('-created_at')
    )
    return render(request, 'bookings/list.html', {
        'bookings': bookings,
    })

@login_required
def create_booking(request, attraction_id):
    """创建预约"""
    from attractions.models import Attraction

    attraction = get_object_or_404(Attraction, id=attraction_id, is_active=True)

    if request.method == 'POST':
        visit_date_str = request.POST.get('visit_date')
        visit_date = parse_date(visit_date_str) if visit_date_str else None
        adult_count = int(request.POST.get('adult_count', 0))
        child_count = int(request.POST.get('child_count', 0))
        student_count = int(request.POST.get('student_count', 0))

        # 计算总人数
        total_count = adult_count + child_count + student_count

        if not visit_date:
            messages.error(request, '请选择正确的游览日期！')
            return redirect('attractions:detail', pk=attraction_id)

        # 验证预约数量
        if total_count <= 0:
            messages.error(request, '请至少选择1张门票！')
            return redirect('attractions:detail', pk=attraction_id)

        # 防重复预约：同一用户在同一日期对同一景点只允许存在一条未取消的预约
        existing_booking_id = (
            Booking.objects.filter(user=request.user, attraction=attraction, visit_date=visit_date)
            .exclude(status='cancelled')
            .order_by('-created_at', '-id')
            .values_list('id', flat=True)
            .first()
        )
        if existing_booking_id:
            messages.error(request, '您已预约该景点在该日期的门票，请勿重复预约。')
            return redirect('bookings:detail', pk=existing_booking_id)

        # 检查容量
        if total_count > attraction.available_slots:
            messages.error(request, f'剩余名额不足！当前剩余 {attraction.available_slots} 个名额。')
            return redirect('attractions:detail', pk=attraction_id)

        # 计算价格
        adult_price = attraction.adult_price or attraction.min_price
        child_price = attraction.child_price or 0
        student_price = attraction.student_price or 0

        total_price = (
            adult_count * adult_price +
            child_count * child_price +
            student_count * student_price
        )

        try:
            with transaction.atomic():
                booking = Booking.objects.create(
                    user=request.user,
                    attraction=attraction,
                    visit_date=visit_date,
                    adult_count=adult_count,
                    child_count=child_count,
                    student_count=student_count,
                    total_price=total_price,
                    status='pending',
                    payment_status='unpaid',
                    contact_phone=request.POST.get('contact_phone') or (
                        request.user.profile.phone
                        if hasattr(request.user, 'profile') and request.user.profile.phone
                        else ''
                    ),
                    contact_email=request.POST.get('contact_email') or request.user.email,
                )

            return redirect('bookings:pay', pk=booking.id)

        except IntegrityError:
            existing_booking_id = (
                Booking.objects.filter(
                    user=request.user,
                    attraction=attraction,
                    visit_date=visit_date,
                )
                .order_by('-created_at')
                .values_list('id', flat=True)
                .first()
            )
            messages.error(request, '预约提交过于频繁或已存在相同订单，请勿重复提交。')
            if existing_booking_id:
                return redirect('bookings:detail', pk=existing_booking_id)
            return redirect('attractions:detail', pk=attraction_id)

        except Exception as e:
            messages.error(request, f'预约失败：{str(e)}')
            return redirect('attractions:detail', pk=attraction_id)

    # GET请求显示预约表单
    return render(request, 'bookings/create.html', {
        'attraction': attraction,
    })

@login_required
def pay_booking(request, pk):
    """模拟支付页面"""
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if booking.status == 'cancelled':
        messages.error(request, '该订单已取消，无法支付。')
        return redirect('bookings:detail', pk=pk)
    if booking.payment_status == 'paid':
        messages.info(request, '该订单已支付。')
        return redirect('bookings:detail', pk=pk)
    return render(request, 'bookings/pay.html', {'booking': booking})


@login_required
def confirm_payment(request, pk):
    """确认支付（模拟支付成功）"""
    if request.method != 'POST':
        return redirect('bookings:pay', pk=pk)

    with transaction.atomic():
        booking = Booking.objects.select_for_update().select_related('attraction').get(pk=pk, user=request.user)

        if booking.status == 'cancelled':
            messages.error(request, '该订单已取消，无法支付。')
            return redirect('bookings:detail', pk=pk)
        if booking.payment_status == 'paid':
            messages.info(request, '该订单已支付。')
            return redirect('bookings:detail', pk=pk)

        attraction = booking.attraction
        if booking.number_of_visitors > attraction.available_slots:
            messages.error(request, f'剩余名额不足！当前剩余 {attraction.available_slots} 个名额。')
            return redirect('bookings:detail', pk=pk)

        booking.payment_status = 'paid'
        booking.paid_at = timezone.now()
        booking.status = 'confirmed'  # 支付即确认（模拟）
        booking.confirmed_at = timezone.now()
        booking.save()

        def _send_confirmation_email():
            send_booking_confirmation_email(booking=booking)

        transaction.on_commit(_send_confirmation_email)

    messages.success(request, f'支付成功！订单号：{booking.id}。')
    return redirect('bookings:detail', pk=pk)

@login_required
def check_duplicate_booking(request, attraction_id):
    """
    供预约页面前端调用：检查当前用户在同一景点同一日期是否已存在未取消预约。
    GET 参数：visit_date=YYYY-MM-DD
    """
    visit_date_str = request.GET.get('visit_date', '')
    visit_date = parse_date(visit_date_str) if visit_date_str else None
    if not visit_date:
        return JsonResponse({'ok': False, 'duplicate': False})

    existing = (
        Booking.objects.filter(
            user=request.user,
            attraction_id=attraction_id,
            visit_date=visit_date,
        )
        .exclude(status='cancelled')
        .order_by('-created_at', '-id')
        .values_list('id', flat=True)
        .first()
    )
    return JsonResponse({'ok': True, 'duplicate': existing is not None, 'booking_id': existing})

@login_required
def booking_detail(request, pk):
    """预约详情"""
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'bookings/detail.html', {
        'booking': booking,
    })

@login_required
def cancel_booking(request, pk):
    """取消预约"""
    booking = get_object_or_404(Booking, pk=pk, user=request.user)

    if booking.status not in ['pending', 'confirmed']:
        messages.error(request, '当前状态不允许取消预约！')
        return redirect('bookings:detail', pk=pk)

    if request.method == 'POST':
        reason = request.POST.get('reason', '')
        other_reason = request.POST.get('other_reason', '')

        if not reason:
            messages.error(request, '请选择取消原因！')
            return render(request, 'bookings/cancel.html', {'booking': booking})

        # 更新预约状态
        booking.status = 'cancelled'
        if booking.payment_status == 'paid':
            booking.payment_status = 'refunded'
            booking.refunded_at = timezone.now()
        booking.save()

        # 创建取消记录
        cancel_text = f"{reason}"
        if other_reason:
            cancel_text += f" - {other_reason}"

        from .models import BookingCancellation
        BookingCancellation.objects.create(
            booking=booking,
            reason=cancel_text,
            refund_amount=booking.total_price  # 假设全额退款
        )

        messages.success(request, '预约已成功取消！')
        return redirect('bookings:detail', pk=pk)

    # GET请求显示取消确认页面
    return render(request, 'bookings/cancel.html', {'booking': booking})
