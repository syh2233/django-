# 旅游景点预约系统

## 项目简介
基于Django 5.2.8框架开发的旅游景点预约系统，支持用户注册、景点浏览、在线预约、搜索、评价等功能。系统采用前后端分离架构设计，具有良好的扩展性和维护性。

## 技术栈

### 后端技术
- **框架**: Django 5.2.8
- **数据库**: MySQL 8.0+
- **Python版本**: 3.8+
- **Web服务器**: Django Development Server (生产环境可使用Nginx + Gunicorn)

### 前端技术
- **UI框架**: Bootstrap 5.1.3
- **图标库**: Font Awesome 6.0.0
- **模板引擎**: Django Template Engine
- **JavaScript**: 原生JS + Bootstrap JS

### 开发工具
- **版本控制**: Git
- **数据库迁移**: Django Migrations
- **包管理**: pip
- **环境管理**: Python venv

## 核心功能

### 1. 用户管理系统
- ✅ 用户注册和登录
- ✅ 个人资料管理
- ✅ 密码重置功能（邮件）
- ✅ 用户权限控制
- ✅ 用户状态管理（启用/禁用）

### 2. 景点管理系统
- ✅ 景点分类管理
- ✅ 景点信息展示（含联系信息：电话、邮箱、服务时间）
- ✅ 景点详情查看（包含真实用户评价数据）
- ✅ 景点浏览量统计
- ✅ 景点图片批量管理
- ✅ 景点状态控制（启用/禁用）
- ✅ 热门景点标记

### 3. 预约管理系统
- ✅ 在线预约功能
- ✅ 预约记录查看
- ✅ 预约状态管理（待确认/已确认/已完成/已取消）
- ✅ 预约取消功能
- ✅ 容量控制
- ✅ 管理员预约审核（确认/取消）

### 4. 搜索功能
- ✅ 关键词搜索
- ✅ 高级筛选（分类、价格、日期）
- ✅ 搜索历史记录
- ✅ 热门搜索统计
- ✅ 多种排序方式
- ✅ 搜索建议功能

### 5. 评价系统
- ✅ 用户评价功能（完整实现）
- ✅ 交互式星级评分系统
- ✅ 评价管理（查看、编辑、删除）
- ✅ 防重复评价机制
- ✅ 游览信息记录（游览日期、游览方式）
- ✅ 自动审核机制
- ✅ 管理员评价审核（通过/拒绝）

### 6. 独立管理后台系统
- ✅ 完全独立的管理后台（`/admin_dashboard/`）
- ✅ 独立的管理员登录系统
- ✅ 用户管理（查看、搜索、启用/禁用）
- ✅ 景点管理（增删改查、状态控制、批量图片更新）
- ✅ 预约管理（状态筛选、审核确认、取消操作）
- ✅ 评价管理（审核状态管理、通过/拒绝/删除）
- ✅ 数据统计与图表展示
  - 用户统计（总数、本月新增、30天注册趋势）
  - 预约统计（状态分布、30天趋势）
  - 收入统计（月度收入、热门景点排行）
- ✅ 响应式管理界面设计

## 系统特色

### 1. 用户体验
- 📱 响应式设计，支持多端访问
- 🎨 现代化UI设计，操作简单直观
- 🚀 页面加载优化，访问速度快
- 🔍 智能搜索，快速找到目标景点
- 🎨 用户认证页面采用分屏设计，蓝色渐变主题
- 📊 个人资料统计数据完全动态化
- 🔧 移除所有硬编码数据，实现数据驱动

### 2. 管理功能
- 📊 完整的预约流程管理
- 🔒 安全的用户认证系统（双层认证）
- 📈 实时数据统计分析与图表展示
- 🛡️ 防恶意预约机制
- 🎯 独立管理后台，与前台系统完全分离
- 📱 响应式管理界面，支持移动端管理

### 3. 技术亮点
- 🏗️ 模块化设计，易于扩展和维护
- 🔧 完整的错误处理机制和用户友好的提示
- 📝 详细的文档说明（项目结构、API、接口对应）
- 🧪 可测试的代码结构
- 🎨 纯CSS实现的数据图表，无需第三方图表库
- 🔄 智能图片管理和批量更新功能
- ⚡ 性能优化（数据库查询优化、分页、静态文件压缩）

### 4. 安全特性
- 🔐 双层权限控制（普通用户 + 管理员）
- 🛡️ CSRF保护和XSS防护
- 🔒 SQL注入防护
- 🚫 防重复评价机制
- 📊 敏感操作记录和审计

## 项目结构
```
tourist_booking_system/
├── tourist_booking_system/    # 项目配置
├── accounts/                  # 用户管理模块
├── attractions/               # 景点管理模块
├── bookings/                  # 预约管理模块
├── search/                    # 搜索功能模块
├── reviews/                   # 评价管理模块
├── admin_dashboard/           # 独立管理后台模块
├── templates/                 # HTML模板
├── static/                    # 静态文件
├── media/                     # 用户上传文件
├── 项目文件结构说明.md         # 详细项目结构文档
├── API接口文档.md             # 完整API接口文档
├── 前后端接口对应文档.md       # 前后端接口映射文档
├── 景点图片更换指南.md         # 图片管理指南
├── update_attraction_images.py # 景点图片批量更新脚本
└── requirements.txt           # Python依赖包列表
```

## 快速开始

### 环境要求
- Python 3.8+
- MySQL 8.0+
- pip

### 安装步骤

1. **克隆项目**
```bash
git clone <项目地址>
cd tourist_booking_system
```

2. **创建虚拟环境**
```bash
python -m venv tourist_booking_env
# Windows
tourist_booking_env\Scripts\activate
# Linux/Mac
source tourist_booking_env/bin/activate
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **配置数据库**
```python
# tourist_booking_system/settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'tourist_booking',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

5. **运行迁移**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **创建超级用户**
```bash
python manage.py createsuperuser
```

7. **启动开发服务器**
```bash
python manage.py runserver
```

8. **访问系统**
- 前台系统: http://localhost:8000
- 独立管理后台: http://localhost:8000/admin_dashboard/
- Django管理后台: http://localhost:8000/admin

### 默认管理员账户
- 用户名: `admin`
- 密码: `admin123`（开发环境，生产环境请修改）

## 配置说明

### 邮件配置
```python
# settings.py
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.qq.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your_email@qq.com'
EMAIL_HOST_PASSWORD = 'your_password'
```

### 静态文件配置
```python
# settings.py
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

## 系统访问地址

### 用户端
- **系统首页**: http://localhost:8000/
- **用户登录**: http://localhost:8000/accounts/login/
- **用户注册**: http://localhost:8000/accounts/register/
- **搜索页面**: http://localhost:8000/search/
- **我的预约**: http://localhost:8000/bookings/
- **我的评价**: http://localhost:8000/reviews/my-reviews/

### 管理端
- **独立管理后台**: http://localhost:8000/admin_dashboard/
  - 管理员登录: http://localhost:8000/admin_dashboard/login/
  - 管理仪表盘: http://localhost:8000/admin_dashboard/dashboard/
  - 用户管理: http://localhost:8000/admin_dashboard/users/
  - 景点管理: http://localhost:8000/admin_dashboard/attractions/
  - 预约管理: http://localhost:8000/admin_dashboard/bookings/
  - 评价管理: http://localhost:8000/admin_dashboard/reviews/
  - 数据统计: http://localhost:8000/admin_dashboard/statistics/

- **Django Admin**: http://localhost:8000/admin/

## 文档说明

本系统包含完整的项目文档：

### 📋 核心文档
- **[项目文件结构说明.md](./项目文件结构说明.md)** - 详细的项目结构和文件说明
- **[API接口文档.md](./API接口文档.md)** - 完整的API接口文档（包含管理后台API）
- **[前后端接口对应文档.md](./前后端接口对应文档.md)** - 前后端接口映射关系和代码示例
- **[景点图片更换指南.md](./景点图片更换指南.md)** - 景点图片管理和批量更新指南

### 🗄️ 数据库设计
主要数据表结构：
- `auth_user` - 用户表（Django内置）
- `accounts_userprofile` - 用户扩展信息表
- `attractions_category` - 景点分类表
- `attractions_attraction` - 景点信息表
- `bookings_booking` - 预约记录表
- `reviews_review` - 评价记录表（含防重复约束）
- `search_searchhistory` - 搜索历史记录表
- `search_popularsearch` - 热门搜索记录表

详细设计请参考：[项目文件结构说明](./项目文件结构说明.md)

## 部署指南

### 开发环境
```bash
python manage.py runserver 0.0.0.0:8000
```

### 生产环境（推荐使用Gunicorn + Nginx）

1. **安装Gunicorn**
```bash
pip install gunicorn
```

2. **启动应用**
```bash
gunicorn tourist_booking_system.wsgi:application
```

3. **Nginx配置**
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location /static/ {
        alias /path/to/your/staticfiles/;
    }

    location /media/ {
        alias /path/to/your/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 测试

### 运行测试
```bash
python manage.py test
```

### 测试覆盖率
```bash
pip install coverage
coverage run --source='.' manage.py test
coverage report
```

## 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 版本历史

- **v1.0.0** (2024-XX-XX)
  - ✨ 初始版本发布
  - ✨ 完成核心功能开发
  - ✨ 完整的用户文档
  - ✨ 评价系统完整实现（修复模板语法错误）
  - ✨ 交互式星级评分功能
  - ✨ 完整的API文档和接口对应文档
  - 🎯 独立管理后台系统（完整实现）
  - 📊 数据统计与图表展示功能
  - 🔄 景点图片批量管理系统
  - 🔐 双层权限控制系统（用户+管理员）
  - 📱 响应式管理界面设计
  - 🎨 用户认证页面UI现代化升级
  - 📊 个人资料数据动态化实现
  - 🔧 全面移除硬编码数据
  - ✅ 评价系统模板语法修复
  - 🛠️ common模块移除和URL优化

## 常见问题

### Q: 如何修改数据库配置？
A: 编辑 `settings.py` 文件中的 `DATABASES` 配置。

### Q: 如何添加新的景点分类？
A: 登录管理后台 http://localhost:8000/admin 或独立管理后台 http://localhost:8000/admin_dashboard/，在景点分类中添加。

### Q: 如何访问独立管理后台？
A: 访问 http://localhost:8000/admin_dashboard/，使用管理员账户登录。默认账户：admin/admin123

### Q: 如何批量更新景点图片？
A: 参考 [景点图片更换指南.md](./景点图片更换指南.md)，使用提供的 `update_attraction_images.py` 脚本进行批量更新。

### Q: 预约成功后如何发送通知？
A: 可以扩展邮件或短信通知功能，在预约成功时触发。

### Q: 如何查看系统统计数据？
A: 访问独立管理后台 -> 数据统计页面，查看用户、预约、收入等各种统计数据和图表。

### Q: 如何备份数据库？
A: 使用 `mysqldump` 命令或Django的数据库备份工具。

### Q: 评价功能不工作怎么办？
A: 检查用户是否已登录，以及是否已经评价过该景点（系统有防重复评价机制）。

### Q: 管理后台无法访问？
A: 确保用户具有 `is_staff` 或 `is_superuser` 权限，并使用正确的管理后台地址：http://localhost:8000/admin_dashboard/

## 技术支持

如有问题，请通过以下方式联系：
- 提交Issue
- 邮件联系: your_email@example.com

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 致谢

- [Django](https://www.djangoproject.com/) - Web框架
- [Bootstrap](https://getbootstrap.com/) - UI框架
- [Font Awesome](https://fontawesome.com/) - 图标库
- [MySQL](https://www.mysql.com/) - 数据库

---

**注意**: 这是一个毕业设计项目，仅供学习和参考使用。在生产环境中使用前，请确保进行充分的安全测试和性能优化。