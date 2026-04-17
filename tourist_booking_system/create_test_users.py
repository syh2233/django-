"""
创建测试用户脚本
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tourist_booking_system.settings')
django.setup()

from django.contrib.auth.models import User


TEST_USERS = [
    {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': '123456',
        'first_name': '测试',
        'last_name': '用户'
    },
    {
        'username': 'lisi',
        'email': 'lisi@example.com',
        'password': '123456',
        'first_name': '李',
        'last_name': '四'
    },
    {
        'username': 'zhangsan',
        'email': 'zhangsan@example.com',
        'password': '123456',
        'first_name': '张',
        'last_name': '三'
    },
    {
        'username': 'wangwu',
        'email': 'wangwu@example.com',
        'password': '123456',
        'first_name': '王',
        'last_name': '五'
    },
    {
        'username': 'user01',
        'email': 'user01@example.com',
        'password': '123456',
        'first_name': '用户',
        'last_name': '01'
    },
]


def main():
    print("开始创建测试用户...")
    print("=" * 60)

    created = 0
    skipped = 0

    for user_data in TEST_USERS:
        username = user_data['username']
        email = user_data['email']
        password = user_data['password']
        first_name = user_data.get('first_name', '')
        last_name = user_data.get('last_name', '')

        # 检查用户是否已存在
        if User.objects.filter(username=username).exists():
            print(f"[--] 用户已存在: {username}")
            skipped += 1
            continue

        # 创建用户
        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        print(f"[OK] 创建成功: {username} ({email})")
        created += 1

    print("=" * 60)
    print(f"创建完成！新增: {created}, 跳过: {skipped}")
    print("\n测试账号列表:")
    for user_data in TEST_USERS:
        print(f"  用户名: {user_data['username']:12} 密码: {user_data['password']}")


if __name__ == '__main__':
    main()
