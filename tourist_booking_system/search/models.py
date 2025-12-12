from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class SearchHistory(models.Model):
    """搜索历史"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    query = models.CharField(max_length=200, verbose_name='搜索关键词')
    results_count = models.PositiveIntegerField(default=0, verbose_name='结果数量')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='搜索时间')

    class Meta:
        verbose_name = '搜索历史'
        verbose_name_plural = '搜索历史'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} - {self.query}'

class PopularSearch(models.Model):
    """热门搜索"""
    query = models.CharField(max_length=200, unique=True, verbose_name='搜索关键词')
    search_count = models.PositiveIntegerField(default=0, verbose_name='搜索次数')
    last_searched = models.DateTimeField(auto_now=True, verbose_name='最后搜索时间')

    class Meta:
        verbose_name = '热门搜索'
        verbose_name_plural = '热门搜索'
        ordering = ['-search_count', '-last_searched']

    def __str__(self):
        return f'{self.query} ({self.search_count}次)'

class SearchSuggestion(models.Model):
    """搜索建议"""
    query = models.CharField(max_length=200, verbose_name='建议关键词')
    category = models.CharField(
        max_length=50,
        choices=[
            ('attraction', '景点'),
            ('location', '地区'),
            ('category', '分类'),
        ],
        verbose_name='建议类型'
    )
    priority = models.PositiveIntegerField(default=0, verbose_name='优先级')
    is_active = models.BooleanField(default=True, verbose_name='是否启用')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '搜索建议'
        verbose_name_plural = '搜索建议'
        ordering = ['-priority', 'query']

    def __str__(self):
        return f'{self.query} - {self.get_category_display()}'