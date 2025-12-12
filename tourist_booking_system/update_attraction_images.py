#!/usr/bin/env python
"""
景点图片批量更新脚本
使用方法: python update_attraction_images.py
"""

import os
import django
from django.conf import settings
from django.core.files import File

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourist_booking_system.settings')
django.setup()

from attractions.models import Attraction

def update_attraction_images():
    """批量更新景点图片"""

    # 图片文件映射 (景点名称 -> 图片文件)
    image_mapping = {
        '黄山风景区': 'huangshan.jpg',
        '长城': 'great_wall.jpg',
        '西湖': 'west_lake.jpg',
        '故宫': 'forbidden_city.jpg',
        # 可以添加更多映射
    }

    # 默认图片列表（用于随机分配）
    default_images = [
        'great_wall.jpg',
        'west_lake.jpg',
        'forbidden_city.jpg'
    ]

    # 创建图片文件目录（如果不存在）
    media_path = settings.MEDIA_ROOT
    images_dir = os.path.join(media_path, 'attraction_images')

    if not os.path.exists(images_dir):
        print(f"错误: 图片目录不存在: {images_dir}")
        return

    print(f"图片目录: {images_dir}")
    print(f"可用图片文件: {os.listdir(images_dir)}")

    # 更新景点图片
    attractions = Attraction.objects.all()
    updated_count = 0

    for attraction in attractions:
        # 根据景点名称选择图片
        image_filename = None

        # 尝试精确匹配
        for name, filename in image_mapping.items():
            if name in attraction.name or attraction.name in name:
                image_filename = filename
                break

        # 如果没有精确匹配，使用默认图片
        if not image_filename:
            import random
            image_filename = random.choice(default_images)

        image_path = os.path.join(images_dir, image_filename)

        if os.path.exists(image_path):
            try:
                # 打开图片文件
                with open(image_path, 'rb') as f:
                    # 更新景点图片
                    attraction.image.save(image_filename, File(f), save=True)
                    print(f"更新景点 '{attraction.name}' 的图片为: {image_filename}")
                    updated_count += 1
            except Exception as e:
                print(f"更新景点 '{attraction.name}' 图片失败: {str(e)}")
        else:
            print(f"图片文件不存在: {image_path}")

    print(f"\n总计更新了 {updated_count} 个景点的图片")

if __name__ == '__main__':
    print("开始更新景点图片...")
    update_attraction_images()
    print("图片更新完成！")