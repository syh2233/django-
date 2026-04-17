from django.shortcuts import render, redirect
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from datetime import datetime, timedelta
from attractions.models import Attraction, Category
from .models import SearchHistory, PopularSearch

def search_home(request):
    """搜索首页 - 包含所有搜索功能"""
    # 获取热门搜索
    popular_searches = PopularSearch.objects.order_by('-search_count')[:10]

    # 获取用户搜索历史
    if request.user.is_authenticated:
        search_history = SearchHistory.objects.filter(user=request.user).order_by('-created_at')[:10]
    else:
        search_history = []

    # 获取所有分类
    categories = Category.objects.all()

    # 如果有搜索参数，显示搜索结果
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    start_date = request.GET.get('start_date', '')
    end_date = request.GET.get('end_date', '')
    sort_by = request.GET.get('sort', 'relevant')

    results = None
    if query or category_id or min_price or max_price:
        results = Attraction.objects.filter(is_active=True)

        # 应用搜索条件
        if query:
            results = results.filter(
                Q(name__icontains=query) |
                Q(description__icontains=query) |
                Q(location__icontains=query)
            )

        # 应用分类筛选
        if category_id:
            results = results.filter(category_id=category_id)

        # 应用价格筛选
        if min_price:
            results = results.filter(min_price__gte=min_price)
        if max_price:
            results = results.filter(min_price__lte=max_price)

        # 应用排序
        if sort_by == 'price_low':
            results = results.order_by('min_price')
        elif sort_by == 'price_high':
            results = results.order_by('-min_price')
        elif sort_by == 'rating':
            results = results.order_by('-rating', '-view_count', 'id')
        elif sort_by == 'popular':
            results = results.order_by_hot()
        else:  # relevant
            if query:
                results = results.order_by('-rating', '-view_count', 'id')
            else:
                results = results.order_by('-created_at', '-id')

        # 分页
        paginator = Paginator(results, 12)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        results = page_obj

        # 记录搜索历史
        if request.user.is_authenticated and query:
            SearchHistory.objects.create(
                user=request.user,
                query=query,
                results_count=paginator.count
            )

        # 更新热门搜索
        if query:
            popular_search, created = PopularSearch.objects.get_or_create(
                query=query,
                defaults={'search_count': 1}
            )
            if not created:
                popular_search.search_count += 1
                popular_search.save()

    return render(request, 'search/home.html', {
        'popular_searches': popular_searches,
        'search_history': search_history,
        'categories': categories,
        'results': results,
        'current_query': query,
        'selected_category': category_id,
        'min_price': min_price,
        'max_price': max_price,
        'start_date': start_date,
        'end_date': end_date,
        'sort_by': sort_by,
    })

def search(request):
    """搜索功能（保持向后兼容）"""
    return search_home(request)

def search_suggestions(request):
    """搜索建议"""
    # 这里可以实现搜索建议逻辑
    return render(request, 'search/suggestions.html')

def search_history(request):
    """搜索历史"""
    if not request.user.is_authenticated:
        from django.contrib import messages
        messages.info(request, '请登录后查看搜索历史')
        return redirect(f"{reverse('accounts:login')}?next={request.path}")

    history = SearchHistory.objects.filter(user=request.user).order_by('-created_at')[:20]
    return render(request, 'search/history.html', {
        'history': history,
    })

def popular_searches(request):
    """热门搜索"""
    popular = PopularSearch.objects.order_by('-search_count')[:20]
    return render(request, 'search/popular.html', {
        'popular': popular,
    })

@login_required
def clear_search_history(request):
    """清空搜索历史"""
    if request.method == 'POST':
        SearchHistory.objects.filter(user=request.user).delete()
        from django.contrib import messages
        messages.success(request, '搜索历史已清空')
    return redirect('search:history')
