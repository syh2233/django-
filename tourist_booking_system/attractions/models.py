from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import Count, Q


class AttractionQuerySet(models.QuerySet):
    def active(self):
        return self.filter(is_active=True)

    def with_popularity(self):
        return self.annotate(
            booking_count=Count(
                'booking',
                filter=Q(booking__status__in=['confirmed', 'completed']),
                distinct=True,
            ),
        )

    def order_by_hot(self):
        return self.with_popularity().order_by('-booking_count', '-view_count', '-rating', 'id')

    def hot(self):
        return self.active().order_by_hot()

class Category(models.Model):
    """景点分类"""
    name = models.CharField(max_length=100, unique=True, verbose_name='分类名称')
    slug = models.SlugField(max_length=100, unique=True, verbose_name='URL别名')
    description = models.TextField(blank=True, verbose_name='描述')
    icon = models.ImageField(upload_to='category_icons/', blank=True, null=True, verbose_name='图标')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '景点分类'
        verbose_name_plural = '景点分类'

    def __str__(self):
        return self.name

class Attraction(models.Model):
    """景点模型"""
    name = models.CharField(max_length=200, verbose_name='景点名称')
    slug = models.SlugField(max_length=200, unique=True, verbose_name='URL别名')
    description = models.TextField(verbose_name='景点描述')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='景点分类')
    location = models.CharField(max_length=300, verbose_name='景点位置')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, verbose_name='纬度')
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, verbose_name='经度')

    # 价格信息
    adult_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, verbose_name='成人票价')
    child_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, verbose_name='儿童票价')
    student_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True, verbose_name='学生票价')
    min_price = models.DecimalField(max_digits=8, decimal_places=2, default=50.00, verbose_name='最低价格')

    # 评分和浏览量
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=4.5, verbose_name='评分')
    view_count = models.PositiveIntegerField(default=0, verbose_name='浏览量')

    # 容量管理
    max_capacity = models.PositiveIntegerField(verbose_name='最大容量')
    current_bookings = models.PositiveIntegerField(default=0, verbose_name='当前预约数')

    # 开放时间
    opening_hours = models.TextField(verbose_name='开放时间')

    # 联系信息
    contact_phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='联系电话')
    contact_email = models.EmailField(blank=True, null=True, verbose_name='联系邮箱')
    service_hours = models.CharField(max_length=50, default='09:00-18:00', verbose_name='服务时间')

    # 景点图片
    image = models.ImageField(upload_to='attraction_images/', verbose_name='主图')

    # 状态
    is_active = models.BooleanField(default=True, verbose_name='是否启用')
    is_featured = models.BooleanField(default=False, verbose_name='是否推荐')

    # 时间戳
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    objects = AttractionQuerySet.as_manager()

    class Meta:
        verbose_name = '景点'
        verbose_name_plural = '景点'

    def __str__(self):
        return self.name

    @property
    def available_slots(self):
        """可用预约名额"""
        return max(0, self.max_capacity - self.current_bookings)

    @property
    def is_available(self):
        """是否可预约"""
        return self.available_slots > 0 and self.is_active

    @property
    def average_rating(self):
        """平均评分"""
        reviews = self.reviews.all()
        if reviews:
            return sum(review.rating for review in reviews) / len(reviews)
        return 0

    @property
    def image_url(self):
        """获取图片URL，支持本地文件和外部URL"""
        if self.image:
            # 如果是外部URL（http开头），直接返回
            if str(self.image).startswith('http'):
                return str(self.image)
            # 否则使用Django的url方法
            try:
                return self.image.url
            except:
                return None
        # 默认占位图
        return 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=1200'
