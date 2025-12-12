from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Booking

@login_required
def booking_list(request):
    """预约列表"""
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'bookings/list.html', {
        'bookings': bookings,
    })

@login_required
def create_booking(request, attraction_id):
    """创建预约"""
    from attractions.models import Attraction

    attraction = get_object_or_404(Attraction, id=attraction_id, is_active=True)

    if request.method == 'POST':
        visit_date = request.POST.get('visit_date')
        adult_count = int(request.POST.get('adult_count', 0))
        child_count = int(request.POST.get('child_count', 0))
        student_count = int(request.POST.get('student_count', 0))

        # 计算总人数
        total_count = adult_count + child_count + student_count

        # 验证预约数量
        if total_count <= 0:
            messages.error(request, '请至少选择1张门票！')
            return redirect('attractions:detail', pk=attraction_id)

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
            # 创建预约记录
            booking = Booking.objects.create(
                user=request.user,
                attraction=attraction,
                visit_date=visit_date,
                adult_count=adult_count,
                child_count=child_count,
                student_count=student_count,
                total_price=total_price,
                status='pending',  # 待确认
                contact_phone=request.user.profile.phone if hasattr(request.user, 'profile') and request.user.profile.phone else '',
                contact_email=request.user.email
            )

            # 更新景点预约数量
            attraction.current_bookings += total_count
            attraction.save(update_fields=['current_bookings'])

            messages.success(
                request,
                f'预约成功！订单号：{booking.id}，请按时前往景点。'
            )
            return redirect('bookings:detail', pk=booking.id)

        except Exception as e:
            messages.error(request, f'预约失败：{str(e)}')
            return redirect('attractions:detail', pk=attraction_id)

    # GET请求显示预约表单
    return render(request, 'bookings/create.html', {
        'attraction': attraction,
    })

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
