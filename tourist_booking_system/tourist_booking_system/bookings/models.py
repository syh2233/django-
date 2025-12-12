from django.db import models
from django.contrib.auth.models import User
from attractions.models import Attraction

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
    visit_time = models.TimeField(verbose_name='游览时间')
    number_of_visitors = models.PositiveIntegerField(verbose_name='游客人数')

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
