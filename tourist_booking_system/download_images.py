#!/usr/bin/env python
import os
import sys
import django
import requests
from urllib.parse import urlparse
from django.core.files.base import ContentFile
import time

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourist_booking_system.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

django.setup()

from attractions.models import Attraction

def download_image(url, filename, attraction_name):
    """下载图片并返回ContentFile对象"""
    try:
        print(f"正在下载 {attraction_name} 的图片...")

        # 设置请求头，模拟浏览器
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'image/webp,image/apng,image/*,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Referer': 'https://www.google.com/',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }

        # 下载图片
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        # 创建ContentFile对象
        return ContentFile(response.content, name=filename)

    except requests.exceptions.RequestException as e:
        print(f"下载 {attraction_name} 图片失败: {str(e)}")
        return None
    except Exception as e:
        print(f"处理 {attraction_name} 图片时出错: {str(e)}")
        return None

def update_attraction_images():
    """更新所有景点的图片"""

    # 景点图片URL映射
    attraction_images = {
        # 自然风光类
        '黄山风景区': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1000&q=80',
        '九寨沟国家公园': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1000&q=80',
        '张家界国家森林公园': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '泰山风景区': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '华山风景区': 'https://images.unsplash.com/photo-1469474968028-56623f02e42e?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 历史文化类
        '故宫博物院': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '秦始皇兵马俑博物馆': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '颐和园': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '天坛公园': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 主题公园类
        '上海迪士尼乐园': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '北京环球影城': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '广州长隆欢乐世界': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 博物馆类
        '中国国家博物馆': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '上海科技馆': 'https://images.unsplash.com/photo-1532094349884-543bc11b234d?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 古镇古村类
        '乌镇古镇': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '丽江古城': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '凤凰古城': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 宗教文化类
        '少林寺': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '峨眉山': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 海滨度假类
        '三亚亚龙湾': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '厦门鼓浪屿': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '青岛金沙滩': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 森林公园类
        '西双版纳热带植物园': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '张家界天门山': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 科技园区类
        '深圳欢乐谷': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '中国科学技术馆': 'https://images.unsplash.com/photo-1532094349884-543bc11b234d?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 民俗风情类
        '西藏布达拉宫': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '大理古城': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 美食街区类
        '成都锦里古街': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '西安回民街': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '武汉户部巷': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',

        # 体育休闲类
        '北京国家体育场（鸟巢）': 'https://images.unsplash.com/photo-1593696140826-c58b021acf8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
        '上海东方明珠广播电视塔': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80',
    }

    print("开始为景点下载图片...")
    print("=" * 60)

    success_count = 0
    fail_count = 0

    # 获取所有景点
    attractions = Attraction.objects.all()
    print(f"找到 {attractions.count()} 个景点")

    for attraction in attractions:
        # 查找对应的图片URL
        image_url = None
        for name, url in attraction_images.items():
            if attraction.name == name:
                image_url = url
                break

        if not image_url:
            # 如果没有找到精确匹配，尝试模糊匹配
            attraction_lower = attraction.name.lower()
            if '黄山' in attraction_lower:
                image_url = attraction_images['黄山风景区']
            elif '九寨沟' in attraction_lower:
                image_url = attraction_images['九寨沟国家公园']
            elif '张家界' in attraction_lower:
                image_url = attraction_images['张家界国家森林公园']
            elif '故宫' in attraction_lower:
                image_url = attraction_images['故宫博物院']
            elif '迪士尼' in attraction_lower:
                image_url = attraction_images['上海迪士尼乐园']
            elif '长城' in attraction_lower:
                image_url = attraction_images['八达岭长城']  # 使用类似的图片
            elif '鸟巢' in attraction_lower:
                image_url = attraction_images['北京国家体育场（鸟巢）']
            elif '东方明珠' in attraction_lower:
                image_url = attraction_images['上海东方明珠广播电视塔']
            elif '天坛' in attraction_lower:
                image_url = attraction_images['天坛公园']
            elif '少林寺' in attraction_lower:
                image_url = attraction_images['少林寺']
            elif '峨眉山' in attraction_lower:
                image_url = attraction_images['峨眉山']
            elif '丽江' in attraction_lower:
                image_url = attraction_images['丽江古城']
            elif '乌镇' in attraction_lower:
                image_url = attraction_images['乌镇古镇']
            elif '西双版纳' in attraction_lower:
                image_url = attraction_images['西双版纳热带植物园']
            elif '鼓浪屿' in attraction_lower:
                image_url = attraction_images['厦门鼓浪屿']
            elif '布达拉' in attraction_lower:
                image_url = attraction_images['西藏布达拉宫']
            elif '兵马俑' in attraction_lower:
                image_url = attraction_images['秦始皇兵马俑博物馆']
            elif '颐和园' in attraction_lower:
                image_url = attraction_images['颐和园']
            elif '泰山' in attraction_lower:
                image_url = attraction_images['泰山风景区']
            elif '华山' in attraction_lower:
                image_url = attraction_images['华山风景区']
            elif '科技馆' in attraction_lower:
                image_url = attraction_images['上海科技馆']
            elif '博物馆' in attraction_lower:
                image_url = attraction_images['中国国家博物馆']
            elif '公园' in attraction_lower:
                image_url = attraction_images['西双版纳热带植物园']
            elif '欢乐谷' in attraction_lower:
                image_url = attraction_images['深圳欢乐谷']
            elif '环球影城' in attraction_lower:
                image_url = attraction_images['北京环球影城']
            elif '三亚' in attraction_lower or '亚龙湾' in attraction_lower:
                image_url = attraction_images['三亚亚龙湾']
            elif '厦门' in attraction_lower:
                image_url = attraction_images['厦门鼓浪屿']
            elif '青岛' in attraction_lower:
                image_url = attraction_images['青岛金沙滩']
            elif '成都' in attraction_lower:
                image_url = attraction_images['成都锦里古街']
            elif '西安' in attraction_lower:
                image_url = attraction_images['西安回民街']
            elif '武汉' in attraction_lower:
                image_url = attraction_images['武汉户部巷']
            elif '凤凰' in attraction_lower:
                image_url = attraction_images['凤凰古城']
            elif '大理' in attraction_lower:
                image_url = attraction_images['大理古城']
            else:
                # 默认图片
                image_url = 'https://images.unsplash.com/photo-1469474968028-56623f02e42e?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'

        if image_url:
            # 生成文件名
            file_extension = '.jpg'
            if 'png' in image_url.lower():
                file_extension = '.png'
            elif 'webp' in image_url.lower():
                file_extension = '.webp'

            filename = f"{attraction.slug}{file_extension}"

            # 下载图片
            image_file = download_image(image_url, filename, attraction.name)

            if image_file:
                try:
                    # 更新景点的图片字段
                    attraction.image = image_file
                    attraction.save(update_fields=['image'])
                    print(f"✅ {attraction.name} - 图片更新成功")
                    success_count += 1
                except Exception as e:
                    print(f"❌ {attraction.name} - 保存图片失败: {str(e)}")
                    fail_count += 1
            else:
                print(f"❌ {attraction.name} - 下载图片失败")
                fail_count += 1
        else:
            print(f"⚠️  {attraction.name} - 未找到合适的图片URL")
            fail_count += 1

        # 添加延迟，避免请求过于频繁
        time.sleep(1)

    print("\n" + "=" * 60)
    print("图片下载完成统计:")
    print(f"✅ 成功: {success_count} 个景点")
    print(f"❌ 失败: {fail_count} 个景点")
    print(f"📊 总计: {attractions.count()} 个景点")
    print("=" * 60)

if __name__ == '__main__':
    update_attraction_images()