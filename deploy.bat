@echo off
chcp 65001 >nul
echo ========================================
echo 景点预约系统 - 快速部署脚本
echo ========================================
echo.

echo [1/5] 检查Python...
python --version
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)
echo.

echo [2/5] 安装依赖...
pip install -r requirements.txt
echo.

echo [3/5] 初始化数据库...
echo 请输入MySQL root密码:
mysql -u root -p < init_tourist_db.sql
if errorlevel 1 (
    echo 错误: 数据库初始化失败
    pause
    exit /b 1
)
echo.

echo [4/5] 迁移数据库...
cd tourist_booking_system
python manage.py migrate --fake
echo.

echo [5/5] 更新景点图片...
python update_images.py
echo.

echo ========================================
echo 部署完成！
echo ========================================
echo.
echo 请创建管理员账号:
python manage.py createsuperuser
echo.

echo 启动服务器...
python manage.py runserver
pause
