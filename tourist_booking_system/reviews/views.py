from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from attractions.models import Attraction
from .models import Review

@login_required
def my_reviews(request):
    """我的评价"""
    reviews = Review.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'reviews/my_reviews.html', {
        'reviews': reviews,
    })

@login_required
def create_review(request, attraction_id):
    """创建评价"""
    attraction = get_object_or_404(Attraction, pk=attraction_id)

    # 检查用户是否已经评价过这个景点
    if Review.objects.filter(user=request.user, attraction=attraction).exists():
        messages.warning(request, '您已经评价过这个景点了！')
        return redirect('attractions:detail', pk=attraction.pk)

    if request.method == 'POST':
        rating = request.POST.get('rating')
        content = request.POST.get('content', '').strip()
        visit_date = request.POST.get('visit_date')
        visit_type = request.POST.get('visit_type')

        # 验证数据
        if not rating or not content:
            messages.error(request, '请填写评分和评价内容！')
            return render(request, 'reviews/create.html', {'attraction': attraction})

        if len(content) < 10:
            messages.error(request, '评价内容至少需要10个字符！')
            return render(request, 'reviews/create.html', {'attraction': attraction})

        try:
            rating = int(rating)
            if rating < 1 or rating > 5:
                messages.error(request, '评分必须在1-5之间！')
                return render(request, 'reviews/create.html', {'attraction': attraction})
        except ValueError:
            messages.error(request, '评分格式错误！')
            return render(request, 'reviews/create.html', {'attraction': attraction})

        # 创建评价
        review = Review.objects.create(
            user=request.user,
            attraction=attraction,
            rating=rating,
            content=content,
            visit_date=visit_date,
            visit_type=visit_type,
            is_approved=True  # 自动审核通过
        )

        # 更新景点评分（简单平均）
        all_reviews = Review.objects.filter(attraction=attraction, is_approved=True)
        total_rating = sum(r.rating for r in all_reviews)
        attraction.rating = total_rating / len(all_reviews)
        attraction.save(update_fields=['rating'])

        messages.success(request, f'您对{attraction.name}的评价发表成功！')
        return redirect('reviews:detail', pk=review.pk)

    return render(request, 'reviews/create.html', {
        'attraction': attraction,
    })

def review_detail(request, pk):
    """评价详情"""
    review = get_object_or_404(Review, pk=pk, is_approved=True)
    return render(request, 'reviews/detail.html', {
        'review': review,
    })

@login_required
def edit_review(request, pk):
    """编辑评价"""
    review = get_object_or_404(Review, pk=pk, user=request.user)

    if request.method == 'POST':
        rating = request.POST.get('rating')
        content = request.POST.get('content', '').strip()
        visit_date = request.POST.get('visit_date')
        visit_type = request.POST.get('visit_type')

        # 验证数据
        if not rating or not content:
            messages.error(request, '请填写评分和评价内容！')
            return render(request, 'reviews/edit.html', {'review': review})

        if len(content) < 10:
            messages.error(request, '评价内容至少需要10个字符！')
            return render(request, 'reviews/edit.html', {'review': review})

        try:
            rating = int(rating)
            if rating < 1 or rating > 5:
                messages.error(request, '评分必须在1-5之间！')
                return render(request, 'reviews/edit.html', {'review': review})
        except ValueError:
            messages.error(request, '评分格式错误！')
            return render(request, 'reviews/edit.html', {'review': review})

        # 更新评价
        review.rating = rating
        review.content = content
        review.visit_date = visit_date or None
        review.visit_type = visit_type or None
        review.save()

        # 更新景点评分
        attraction = review.attraction
        all_reviews = Review.objects.filter(attraction=attraction, is_approved=True)
        if all_reviews.exists():
            total_rating = sum(r.rating for r in all_reviews)
            attraction.rating = total_rating / len(all_reviews)
            attraction.save(update_fields=['rating'])

        messages.success(request, f'您对{attraction.name}的评价已更新！')
        return redirect('reviews:detail', pk=review.pk)

    return render(request, 'reviews/edit.html', {
        'review': review,
    })

@login_required
def delete_review(request, pk):
    """删除评价"""
    review = get_object_or_404(Review, pk=pk, user=request.user)

    if request.method == 'POST':
        attraction = review.attraction
        attraction_name = attraction.name

        # 删除评价
        review.delete()

        # 更新景点评分（重新计算剩余评价的平均分）
        remaining_reviews = Review.objects.filter(attraction=attraction, is_approved=True)
        if remaining_reviews.exists():
            total_rating = sum(r.rating for r in remaining_reviews)
            attraction.rating = total_rating / len(remaining_reviews)
        else:
            attraction.rating = 0  # 如果没有评价了，评分设为0

        attraction.save(update_fields=['rating'])

        messages.success(request, f'您对{attraction_name}的评价已删除！')
        return redirect('attractions:detail', pk=attraction.pk)

    return render(request, 'reviews/delete.html', {
        'review': review,
    })
