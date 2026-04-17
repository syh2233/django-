"""
快速更新景点图片 - 使用外部URL
不下载图片，直接在数据库中存储图片URL
需要先运行: pip install requests
"""
import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourist_booking_system.settings')
django.setup()

from attractions.models import Attraction


# 景点对应的图片URL（来自Unsplash等免费图库）
ATTRACTION_IMAGES = {
    '黄山风景区': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=1200',
    '九寨沟国家公园': 'https://images.unsplash.com/photo-1508804052814-cd3ba865a116?w=1200',
    '张家界国家森林公园': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=1200',
    '泰山风景区': 'https://images.unsplash.com/photo-1528237625458-a62adde7bb43?w=1200',
    '华山风景区': 'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=1200',
    '故宫博物院': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=1200',
    '秦始皇兵马俑博物馆': 'https://images.unsplash.com/photo-1587135941948-670b381f08ce?w=1200',
    '颐和园': 'https://images.unsplash.com/photo-1547981609-4b6bfe67ca0b?w=1200',
    '天坛公园': 'https://images.unsplash.com/photo-1599571234909-29ed5d1321d6?w=1200',
    '上海迪士尼乐园': 'https://images.unsplash.com/photo-1565072158769-3beb585f9b98?w=1200',
    '北京环球影城': 'https://images.unsplash.com/photo-1563911302283-d2bc129e7570?w=1200',
    '广州长隆欢乐世界': 'https://images.unsplash.com/photo-1511447333015-45b65e60f6d5?w=1200',
    '中国国家博物馆': 'https://images.unsplash.com/photo-1554907984-15263bfd63bd?w=1200',
    '上海科技馆': 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=1200',
    '乌镇古镇': 'https://images.unsplash.com/photo-1548266652-99cf277df8c9?w=1200',
    '丽江古城': 'https://images.unsplash.com/photo-1568572170793-9b20232131ff?w=1200',
    '凤凰古城': 'https://images.unsplash.com/photo-1528181304800-259b08848526?w=1200',
    '少林寺': 'https://images.unsplash.com/photo-1548266652-99cf277df8c9?w=1200',
    '峨眉山': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=1200',
    '三亚亚龙湾': 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=1200',
    '厦门鼓浪屿': 'https://images.unsplash.com/photo-1528181304800-259b08848526?w=1200',
    '青岛金沙滩': 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=1200',
    '西双版纳热带植物园': 'https://images.unsplash.com/photo-1459411552884-841db9b3cc2a?w=1200',
    '张家界天门山': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=1200',
    '深圳欢乐谷': 'https://images.unsplash.com/photo-1511447333015-45b65e60f6d5?w=1200',
    '中国科学技术馆': 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=1200',
    '西藏布达拉宫': 'https://images.unsplash.com/photo-1548266652-99cf277df8c9?w=1200',
    '大理古城': 'https://images.unsplash.com/photo-1568572170793-9b20232131ff?w=1200',
    '成都锦里古街': 'https://images.unsplash.com/photo-1569098734392-76736f259279?w=1200',
    '西安回民街': 'https://images.unsplash.com/photo-1569949381669-ecf31ae8e613?w=1200',
    '武汉户部巷': 'https://images.unsplash.com/photo-1569949381669-ecf31ae8e613?w=1200',
    '北京国家体育场（鸟巢）': 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=1200',
    '上海东方明珠广播电视塔': 'https://images.unsplash.com/photo-1548919973-5cef591cdbc9?w=1200',
    '成都欢乐谷': 'https://images.unsplash.com/photo-1511447333015-45b65e60f6d5?w=1200',
}


def main():
    print("Starting attraction image update...")
    print("=" * 60)

    updated = 0
    not_found = 0

    attractions = Attraction.objects.all()

    for attraction in attractions:
        if attraction.name in ATTRACTION_IMAGES:
            # 直接更新image字段为URL
            attraction.image = ATTRACTION_IMAGES[attraction.name]
            attraction.save(update_fields=['image'])
            print(f"[OK] {attraction.name}: {ATTRACTION_IMAGES[attraction.name][:60]}...")
            updated += 1
        else:
            if not_found < 5:
                print(f"[--] No image found: {attraction.name}")
            not_found += 1

    print("=" * 60)
    print(f"Update complete!")
    print(f"Updated: {updated} attractions")
    if not_found > 0:
        print(f"Not found: {not_found} attractions")


if __name__ == '__main__':
    main()
