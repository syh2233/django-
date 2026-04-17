"""
更新景点图片管理命令
从Unsplash获取免费景点图片并更新到数据库
"""
import os
import requests
from django.core.management.base import BaseCommand
from django.core.files import File
from django.conf import settings
from attractions.models import Attraction


# 景点对应的Unsplash图片URL（免费商用图片）
ATTRACTION_IMAGES = {
    '黄山风景区': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=1200&h=800&fit=crop',
    '九寨沟国家公园': 'https://images.unsplash.com/photo-1508804052814-cd3ba865a116?w=1200&h=800&fit=crop',
    '张家界国家森林公园': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=1200&h=800&fit=crop',
    '泰山风景区': 'https://images.unsplash.com/photo-1528237625458-a62adde7bb43?w=1200&h=800&fit=crop',
    '华山风景区': 'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=1200&h=800&fit=crop',
    '故宫博物院': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=1200&h=800&fit=crop',
    '秦始皇兵马俑博物馆': 'https://images.unsplash.com/photo-1587135941948-670b381f08ce?w=1200&h=800&fit=crop',
    '颐和园': 'https://images.unsplash.com/photo-1547981609-4b6bfe67ca0b?w=1200&h=800&fit=crop',
    '天坛公园': 'https://images.unsplash.com/photo-1599571234909-29ed5d1321d6?w=1200&h=800&fit=crop',
    '上海迪士尼乐园': 'https://images.unsplash.com/photo-1565072158769-3beb585f9b98?w=1200&h=800&fit=crop',
    '北京环球影城': 'https://images.unsplash.com/photo-1563911302283-d2bc129e7570?w=1200&h=800&fit=crop',
    '广州长隆欢乐世界': 'https://images.unsplash.com/photo-1511447333015-45b65e60f6d5?w=1200&h=800&fit=crop',
    '中国国家博物馆': 'https://images.unsplash.com/photo-1554907984-15263bfd63bd?w=1200&h=800&fit=crop',
    '上海科技馆': 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=1200&h=800&fit=crop',
    '乌镇古镇': 'https://images.unsplash.com/photo-1548266652-99cf277df8c9?w=1200&h=800&fit=crop',
    '丽江古城': 'https://images.unsplash.com/photo-1568572170793-9b20232131ff?w=1200&h=800&fit=crop',
    '凤凰古城': 'https://images.unsplash.com/photo-1528181304800-259b08848526?w=1200&h=800&fit=crop',
    '少林寺': 'https://images.unsplash.com/photo-1548266652-99cf277df8c9?w=1200&h=800&fit=crop',
    '峨眉山': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=1200&h=800&fit=crop',
    '三亚亚龙湾': 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=1200&h=800&fit=crop',
    '厦门鼓浪屿': 'https://images.unsplash.com/photo-1528181304800-259b08848526?w=1200&h=800&fit=crop',
    '青岛金沙滩': 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=1200&h=800&fit=crop',
    '西双版纳热带植物园': 'https://images.unsplash.com/photo-1459411552884-841db9b3cc2a?w=1200&h=800&fit=crop',
    '张家界天门山': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=1200&h=800&fit=crop',
    '深圳欢乐谷': 'https://images.unsplash.com/photo-1511447333015-45b65e60f6d5?w=1200&h=800&fit=crop',
    '中国科学技术馆': 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=1200&h=800&fit=crop',
    '西藏布达拉宫': 'https://images.unsplash.com/photo-1548266652-99cf277df8c9?w=1200&h=800&fit=crop',
    '大理古城': 'https://images.unsplash.com/photo-1568572170793-9b20232131ff?w=1200&h=800&fit=crop',
    '成都锦里古街': 'https://images.unsplash.com/photo-1569098734392-76736f259279?w=1200&h=800&fit=crop',
    '西安回民街': 'https://images.unsplash.com/photo-1569949381669-ecf31ae8e613?w=1200&h=800&fit=crop',
    '武汉户部巷': 'https://images.unsplash.com/photo-1569949381669-ecf31ae8e613?w=1200&h=800&fit=crop',
    '北京国家体育场（鸟巢）': 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=1200&h=800&fit=crop',
    '上海东方明珠广播电视塔': 'https://images.unsplash.com/photo-1548919973-5cef591cdbc9?w=1200&h=800&fit=crop',
    '成都欢乐谷': 'https://images.unsplash.com/photo-1511447333015-45b65e60f6d5?w=1200&h=800&fit=crop',
}


class Command(BaseCommand):
    help = 'Update attraction images from online sources'

    def add_arguments(self, parser):
        parser.add_argument(
            '--dry-run',
            action='store_true',
            dest='dry_run',
            help='Show what would be updated without actually updating',
        )
        parser.add_argument(
            '--skip-download',
            action='store_true',
            dest='skip_download',
            help='Only update image URLs without downloading',
        )

    def handle(self, *args, **options):
        dry_run = options.get('dry_run', False)
        skip_download = options.get('skip_download', False)

        # 创建图片目录
        image_dir = os.path.join(settings.MEDIA_ROOT, 'attraction_images')
        if not dry_run and not skip_download:
            os.makedirs(image_dir, exist_ok=True)
            self.stdout.write(f'Created directory: {image_dir}')

        updated_count = 0
        not_found_count = 0
        error_count = 0

        attractions = Attraction.objects.all()

        for attraction in attractions:
            if attraction.name in ATTRACTION_IMAGES:
                image_url = ATTRACTION_IMAGES[attraction.name]

                if dry_run:
                    self.stdout.write(
                        f'[DRY RUN] Would update: {attraction.name} -> {image_url}'
                    )
                    updated_count += 1
                    continue

                if skip_download:
                    # 只更新URL，不下载文件
                    attraction.image = image_url
                    attraction.save()
                    self.stdout.write(
                        self.style.SUCCESS(f'Updated URL: {attraction.name}')
                    )
                    updated_count += 1
                    continue

                # 下载图片并保存到本地
                try:
                    # 生成文件名
                    ext = os.path.splitext(image_url)[1] or '.jpg'
                    filename = f"{attraction.slug}{ext}"
                    filepath = os.path.join(image_dir, filename)

                    # 下载图片
                    response = requests.get(image_url, stream=True, timeout=30)
                    if response.status_code == 200:
                        with open(filepath, 'wb') as f:
                            for chunk in response.iter_content(1024):
                                f.write(chunk)

                        # 更新数据库
                        with open(filepath, 'rb') as f:
                            attraction.image.save(
                                f'attraction_images/{filename}',
                                File(f),
                                save=True
                            )

                        self.stdout.write(
                            self.style.SUCCESS(
                                f'✓ Downloaded and updated: {attraction.name}'
                            )
                        )
                        updated_count += 1
                    else:
                        self.stdout.write(
                            self.style.WARNING(
                                f'✗ Failed to download {attraction.name}: HTTP {response.status_code}'
                            )
                        )
                        error_count += 1

                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'✗ Error updating {attraction.name}: {str(e)}')
                    )
                    error_count += 1
            else:
                not_found_count += 1
                if not_found_count <= 5:  # 只显示前5个
                    self.stdout.write(
                        self.style.WARNING(f'No image configured for: {attraction.name}')
                    )

        # 总结
        self.stdout.write('\n' + '='*50)
        self.stdout.write('Summary:')
        self.stdout.write(f'  Updated: {updated_count}')
        self.stdout.write(f'  Not found: {not_found_count}')
        self.stdout.write(f'  Errors: {error_count}')

        if dry_run:
            self.stdout.write(self.style.WARNING('\nThis was a DRY RUN. Use without --dry-run to actually update.'))
