from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from attractions.models import Attraction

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
    title = models.CharField(max_length=200, verbose_name='评价标题')
    content = models.TextField(verbose_name='评价内容')

    # 图片
    images = models.ImageField(upload_to='review_images/', blank=True, null=True, verbose_name='评价图片')

    # 是否推荐
    is_recommended = models.BooleanField(default=True, verbose_name='是否推荐')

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
