from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Attraction, Category
from datetime import datetime

def attraction_list(request):
    """景点列表 - 首页"""
    # 获取所有景点类别
    categories = Category.objects.all()

    # 获取推荐景点（评分最高的前8个）
    featured_attractions = Attraction.objects.filter(
        is_active=True
    ).order_by('-created_at')[:8]

    # 获取热门景点（按推荐状态排序的前6个）
    popular_attractions = Attraction.objects.filter(
        is_active=True,
        is_featured=True
    ).order_by('-created_at')[:6]

    # 获取最新添加的景点（用于分页显示）
    all_attractions = Attraction.objects.filter(is_active=True).order_by('-created_at')

    # 分页
    paginator = Paginator(all_attractions, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'attractions/list.html', {
        'categories': categories,
        'featured_attractions': featured_attractions,
        'popular_attractions': popular_attractions,
        'results': page_obj,  # 使用results名称保持与模板一致
        'today': datetime.now().date(),
    })

def attraction_detail(request, pk):
    """景点详情"""
    attraction = get_object_or_404(Attraction, pk=pk, is_active=True)

    # 增加浏览量
    attraction.view_count += 1
    attraction.save(update_fields=['view_count'])

    # 获取相似景点推荐（同类型的其他景点）
    similar_attractions = Attraction.objects.filter(
        category=attraction.category,
        is_active=True
    ).exclude(pk=attraction.pk).order_by('-view_count')[:3]

    # 获取用户评价
    from reviews.models import Review
    attraction_reviews = Review.objects.filter(
        attraction=attraction,
        is_approved=True
    ).order_by('-created_at')

    return render(request, 'attractions/detail.html', {
        'attraction': attraction,
        'similar_attractions': similar_attractions,
        'reviews': attraction_reviews,
    })

def attraction_by_category(request, category):
    """按分类显示景点"""
    category_obj = get_object_or_404(Category, slug=category)
    attractions = Attraction.objects.filter(category=category_obj, is_active=True)
    return render(request, 'attractions/category.html', {
        'category': category_obj,
        'attractions': attractions,
    })
