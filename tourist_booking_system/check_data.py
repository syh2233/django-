#!/usr/bin/env python
import os
import sys
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourist_booking_system.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

django.setup()

from attractions.models import Category, Attraction

def check_data():
    print("=" * 50)
    print("景点预约系统 - 数据统计")
    print("=" * 50)

    print(f"分类数量: {Category.objects.count()}")
    print(f"景点数量: {Attraction.objects.count()}")
    print()

    print("各分类景点数量:")
    print("-" * 30)
    for cat in Category.objects.all():
        count = cat.attraction_set.count()
        print(f"{cat.name:8} : {count:2}个景点")

    print("\n推荐景点:")
    print("-" * 30)
    featured_attractions = Attraction.objects.filter(is_featured=True)
    print(f"推荐景点总数: {featured_attractions.count()}")

    print("\n前5个推荐景点:")
    for attraction in featured_attractions[:5]:
        print(f"• {attraction.name} ({attraction.category.name})")

    print("\n价格范围:")
    print("-" * 30)
    attractions = Attraction.objects.all()
    if attractions:
        prices = [a.min_price for a in attractions if a.min_price > 0]
        if prices:
            print(f"最低价格: ¥{min(prices):.2f}")
            print(f"最高价格: ¥{max(prices):.2f}")
            print(f"平均价格: ¥{sum(prices)/len(prices):.2f}")
        else:
            print("暂无收费景点")

    print("\n评分统计:")
    print("-" * 30)
    ratings = [a.rating for a in attractions if a.rating]
    if ratings:
        print(f"平均评分: {sum(ratings)/len(ratings):.2f}")
        print(f"最高评分: {max(ratings)}")
        print(f"最低评分: {min(ratings)}")

    print("\n数据加载完成！")
    print("=" * 50)

if __name__ == '__main__':
    check_data()