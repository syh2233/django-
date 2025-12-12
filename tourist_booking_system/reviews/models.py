from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator
from attractions.models import Attraction

User = get_user_model()

class Review(models.Model):
    """评价模型"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    attraction = models.ForeignKey(Attraction, on_delete=models.CASCADE, related_name='reviews', verbose_name='景点')

    # 评分
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name='评分'
    )

    # 评价内容
    content = models.TextField(verbose_name='评价内容')

    # 游览信息
    visit_date = models.DateField(null=True, blank=True, verbose_name='游览日期')
    visit_type = models.CharField(
        max_length=20,
        choices=[
            ('family', '家庭出游'),
            ('friends', '朋友聚会'),
            ('couple', '情侣约会'),
            ('solo', '独自旅行'),
            ('business', '商务出行'),
        ],
        blank=True,
        verbose_name='游览方式'
    )

    # 状态
    is_approved = models.BooleanField(default=False, verbose_name='是否已审核')

    # 时间戳
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '评价'
        verbose_name_plural = '评价'
        unique_together = ['user', 'attraction']  # 每个用户对每个景点只能评价一次
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} - {self.attraction.name} - {self.rating}星'

class ReviewReply(models.Model):
    """评价回复"""
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='replies', verbose_name='评价')
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='回复用户')  # 可能是景点管理员
    content = models.TextField(verbose_name='回复内容')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '评价回复'
        verbose_name_plural = '评价回复'
        ordering = ['created_at']

    def __str__(self):
        return f'回复: {self.review}'