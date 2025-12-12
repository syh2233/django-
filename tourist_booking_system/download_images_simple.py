#!/usr/bin/env python
import os
import sys
import django
import urllib.request
import urllib.parse
from urllib.error import URLError, HTTPError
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
        }

        # 创建请求对象
        req = urllib.request.Request(url, headers=headers)

        # 下载图片
        with urllib.request.urlopen(req, timeout=30) as response:
            image_data = response.read()

        # 创建ContentFile对象
        return ContentFile(image_data, name=filename)

    except (URLError, HTTPError) as e:
        print(f"下载 {attraction_name} 图片失败: {str(e)}")
        return None
    except Exception as e:
        print(f"处理 {attraction_name} 图片时出错: {str(e)}")
        return None

def update_attraction_images():
    """更新所有景点的图片"""

    # 景点图片URL映射 - 使用不同的图片源
    attraction_images = {
        # 自然风光类
        '黄山风景区': 'https://picsum.photos/800/600?random=huangshan',
        '九寨沟国家公园': 'https://picsum.photos/800/600?random=jiuzhaigou',
        '张家界国家森林公园': 'https://picsum.photos/800/600?random=zhangjiajie',
        '泰山风景区': 'https://picsum.photos/800/600?random=taishan',
        '华山风景区': 'https://picsum.photos/800/600?random=huashan',

        # 历史文化类
        '故宫博物院': 'https://picsum.photos/800/600?random=gugong',
        '秦始皇兵马俑博物馆': 'https://picsum.photos/800/600?random=bingmayong',
        '颐和园': 'https://picsum.photos/800/600?random=yiheyuan',
        '天坛公园': 'https://picsum.photos/800/600?random=tiantan',

        # 主题公园类
        '上海迪士尼乐园': 'https://picsum.photos/800/600?random=disney',
        '北京环球影城': 'https://picsum.photos/800/600?random=universal',
        '广州长隆欢乐世界': 'https://picsum.photos/800/600?random=chimelong',

        # 博物馆类
        '中国国家博物馆': 'https://picsum.photos/800/600?random=museum',
        '上海科技馆': 'https://picsum.photos/800/600?random=tech',

        # 古镇古村类
        '乌镇古镇': 'https://picsum.photos/800/600?random=wuzhen',
        '丽江古城': 'https://picsum.photos/800/600?random=lijiang',
        '凤凰古城': 'https://picsum.photos/800/600?random=fenghuang',

        # 宗教文化类
        '少林寺': 'https://picsum.photos/800/600?random=shaolin',
        '峨眉山': 'https://picsum.photos/800/600?random=emei',

        # 海滨度假类
        '三亚亚龙湾': 'https://picsum.photos/800/600?random=sanya',
        '厦门鼓浪屿': 'https://picsum.photos/800/600?random=gulangyu',
        '青岛金沙滩': 'https://picsum.photos/800/600?random=qingdao',

        # 森林公园类
        '西双版纳热带植物园': 'https://picsum.photos/800/600?random=xishuangbanna',
        '张家界天门山': 'https://picsum.photos/800/600?random=tianmen',

        # 科技园区类
        '深圳欢乐谷': 'https://picsum.photos/800/600?random=shenzhen',
        '中国科学技术馆': 'https://picsum.photos/800/600?random=beijing',

        # 民俗风情类
        '西藏布达拉宫': 'https://picsum.photos/800/600?random=potala',
        '大理古城': 'https://picsum.photos/800/600?random=dali',

        # 美食街区类
        '成都锦里古街': 'https://picsum.photos/800/600?random=jinli',
        '西安回民街': 'https://picsum.photos/800/600?random=huijie',
        '武汉户部巷': 'https://picsum.photos/800/600?random=wuhan',

        # 体育休闲类
        '北京国家体育场（鸟巢）': 'https://picsum.photos/800/600?random=birdnest',
        '上海东方明珠广播电视塔': 'https://picsum.photos/800/600?random=pearl',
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
            elif '环球影城' in attraction_lower:
                image_url = attraction_images['北京环球影城']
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
                image_url = f"https://picsum.photos/800/600?random={attraction.slug}"

        if image_url:
            # 生成文件名
            filename = f"{attraction.slug}.jpg"

            # 下载图片
            image_file = download_image(image_url, filename, attraction.name)

            if image_file:
                try:
                    # 更新景点的图片字段
                    attraction.image = image_file
                    attraction.save(update_fields=['image'])
                    print(f"[SUCCESS] {attraction.name} - 图片更新成功")
                    success_count += 1
                except Exception as e:
                    print(f"[ERROR] {attraction.name} - 保存图片失败: {str(e)}")
                    fail_count += 1
            else:
                print(f"[ERROR] {attraction.name} - 下载图片失败")
                fail_count += 1
        else:
            print(f"[WARNING] {attraction.name} - 未找到合适的图片URL")
            fail_count += 1

        # 添加延迟，避免请求过于频繁
        time.sleep(0.5)

    print("\n" + "=" * 60)
    print("图片下载完成统计:")
    print(f"[SUCCESS] 成功: {success_count} 个景点")
    print(f"[ERROR] 失败: {fail_count} 个景点")
    print(f"[TOTAL] 总计: {attractions.count()} 个景点")
    print("=" * 60)

if __name__ == '__main__':
    update_attraction_images()