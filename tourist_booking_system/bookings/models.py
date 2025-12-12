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

    def __str__(self):
        return f'{self.user.username} - {self.attraction.name} - {self.visit_date}'

    def save(self, *args, **kwargs):
        """保存时更新景点的预约数量"""
        is_new = self.pk is None
        old_status = None

        if not is_new:
            old_booking = Booking.objects.get(pk=self.pk)
            old_status = old_booking.status

        super().save(*args, **kwargs)

        # 更新景点预约数量
        visitor_count = self.number_of_visitors
        if is_new and self.status in ['confirmed', 'pending']:
            self.attraction.current_bookings += visitor_count
            self.attraction.save()
        elif old_status and old_status in ['confirmed', 'pending'] and self.status == 'cancelled':
            self.attraction.current_bookings = max(0, self.attraction.current_bookings - visitor_count)
            self.attraction.save()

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