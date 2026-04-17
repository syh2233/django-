from django.db import models
from django.contrib.auth import get_user_model
from attractions.models import Attraction

User = get_user_model()

class Booking(models.Model):
    """预约模型"""
    STATUS_CHOICES = [
        ('pending', '待确认'),
        ('confirmed', '已确认'),
        ('cancelled', '已取消'),
        ('completed', '已完成'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('unpaid', '未支付'),
        ('paid', '已支付'),
        ('refunded', '已退款'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    attraction = models.ForeignKey(Attraction, on_delete=models.CASCADE, verbose_name='景点')

    # 预约信息
    visit_date = models.DateField(verbose_name='游览日期')
    adult_count = models.PositiveIntegerField(default=0, verbose_name='成人数量')
    child_count = models.PositiveIntegerField(default=0, verbose_name='儿童数量')
    student_count = models.PositiveIntegerField(default=0, verbose_name='学生数量')

    @property
    def number_of_visitors(self):
        """总游客人数"""
        return self.adult_count + self.child_count + self.student_count

    # 价格信息
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='总价格')

    # 状态
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')

    # 支付信息（模拟支付）
    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS_CHOICES,
        default='unpaid',
        verbose_name='支付状态',
    )
    paid_at = models.DateTimeField(null=True, blank=True, verbose_name='支付时间')
    refunded_at = models.DateTimeField(null=True, blank=True, verbose_name='退款时间')

    # 用于支持“未取消预约唯一”的数据库约束：
    # - 未取消(status!=cancelled)时为 1
    # - 已取消(status==cancelled)时为 NULL（从而允许同一用户/景点/日期存在多条取消记录）
    active_marker = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        default=1,
        editable=False,
        verbose_name='活跃标记',
    )

    # 联系信息
    contact_phone = models.CharField(max_length=15, verbose_name='联系电话')
    contact_email = models.EmailField(verbose_name='联系邮箱')

    # 备注信息
    notes = models.TextField(blank=True, verbose_name='备注')

    # 时间戳
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    confirmed_at = models.DateTimeField(null=True, blank=True, verbose_name='确认时间')

    class Meta:
        verbose_name = '预约'
        verbose_name_plural = '预约'
        ordering = ['-created_at']
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'attraction', 'visit_date', 'active_marker'],
                name='uniq_booking_user_attraction_date_active_marker',
            ),
        ]

    def __str__(self):
        return f'{self.user.username} - {self.attraction.name} - {self.visit_date}'

    def _should_count_for_capacity(self):
        return self.status == 'confirmed' and self.payment_status == 'paid'

    def save(self, *args, **kwargs):
        """保存时更新景点的预约数量"""
        is_new = self.pk is None
        old_status = None
        old_should_count = False
        old_visitor_count = 0

        if not is_new:
            old_booking = Booking.objects.get(pk=self.pk)
            old_status = old_booking.status
            old_should_count = old_booking._should_count_for_capacity()
            old_visitor_count = old_booking.number_of_visitors if old_should_count else 0

        self.active_marker = None if self.status == 'cancelled' else 1

        super().save(*args, **kwargs)

        # 更新景点预约数量
        new_should_count = self._should_count_for_capacity()
        new_visitor_count = self.number_of_visitors if new_should_count else 0
        delta = new_visitor_count - old_visitor_count

        if is_new and delta == 0:
            return
        if not is_new and delta == 0:
            return

        attraction = self.attraction
        attraction.current_bookings = max(0, attraction.current_bookings + delta)
        attraction.save(update_fields=['current_bookings'])

class BookingCancellation(models.Model):
    """预约取消记录"""
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, verbose_name='预约')
    reason = models.TextField(verbose_name='取消原因')
    cancelled_at = models.DateTimeField(auto_now_add=True, verbose_name='取消时间')
    refund_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='退款金额')

    class Meta:
        verbose_name = '预约取消记录'
        verbose_name_plural = '预约取消记录'

    def __str__(self):
        return f'{self.booking} - 取消记录'
